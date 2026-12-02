"""Apply one configuration to both importable newsletter workflow files."""
import argparse, copy, json, re
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parent
FILES=['Newsletter-Campaigns.json','Newsletter-Consent-Sync.json']

def validate(c):
    expected=json.loads((ROOT/'config.example.json').read_text('utf8'))
    if set(c)!=set(expected):raise ValueError('Keep exactly the keys from config.example.json')
    for key in ['site_url','cta_url','marketing_api_url','public_unsubscribe_url']:
        u=urlsplit(c[key])
        if u.scheme!='https' or not u.hostname or u.username or u.password or u.fragment or re.search(r'[\s<>"\']',c[key]):raise ValueError('Invalid HTTPS URL: '+key)
        if key=='public_unsubscribe_url' and u.query:raise ValueError('Unsubscribe URL must not have a query')
    for value in c['cta_origins']:
        u=urlsplit(value)
        if u.scheme!='https' or not u.hostname or u.username or u.password or u.path or u.query or u.fragment:raise ValueError('CTA allowlist entries must be HTTPS origins without a trailing slash')
    origin=lambda value:'https://'+urlsplit(value).netloc
    if origin(c['cta_url']) not in c['cta_origins'] or origin(c['site_url']) not in c['cta_origins']:raise ValueError('Allow the website and CTA origins in cta_origins')
    if c['logo_url'] and (urlsplit(c['logo_url']).scheme!='https' or origin(c['logo_url']) not in c['cta_origins']):raise ValueError('Host the optional logo on an allowed origin')
    if not isinstance(c['brand_name'],str) or not c['brand_name'].strip() or re.search(r'[\r\n<>]',c['brand_name']):raise ValueError('Invalid sender display name')
    for key in ['sender_email','reply_to','archive_email']:
        if key=='archive_email' and not c[key]:continue
        if not re.fullmatch(r'[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+',c[key]):raise ValueError('Invalid email: '+key)
    if set(c['notion_sources'])!=set(expected['notion_sources']):raise ValueError('All six Notion data source IDs are required')
    ids=list(c['notion_sources'].values())
    if len(set(ids))!=6 or any(not re.fullmatch(r'[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}',v) or v.startswith('00000000-') for v in ids):raise ValueError('Use six distinct real Notion data source UUIDs')
    if not re.fullmatch(r'[a-z][a-z0-9-]{4,28}[a-z0-9]',c['firestore_project']) or c['firestore_project']=='newsletter-project':raise ValueError('Set the Firestore project ID')
    for key in ['users_collection','pages_collection','workspaces_collection']:
        if not isinstance(c[key],str) or not c[key] or '/' in c[key]:raise ValueError('Use a root collection name: '+key)
    if not isinstance(c['private_domains'],list) or any(not re.fullmatch(r'[a-zA-Z0-9.-]+',v) for v in c['private_domains']):raise ValueError('private_domains must contain hostnames')
    if any(urlsplit(c[key]).hostname=='example.com' for key in ['site_url','marketing_api_url','public_unsubscribe_url']):raise ValueError('Replace the example URLs before creating configured workflows')

def configure(c,out):
    validate(c)
    baseline=json.loads((ROOT/'config.example.json').read_text('utf8'))
    replacements=dict(zip(baseline['notion_sources'].values(),c['notion_sources'].values()))
    def walk(value):
        if isinstance(value,list):return [walk(v) for v in value]
        if isinstance(value,dict):return {k:walk(v) for k,v in value.items()}
        if isinstance(value,str):
            for a,b in replacements.items():value=value.replace(a,b)
            value=re.sub(r'// newsletter-config:start\nconst NEWSLETTER_CONFIG = .*?;\n// newsletter-config:end',lambda _: '// newsletter-config:start\nconst NEWSLETTER_CONFIG = '+json.dumps(c,ensure_ascii=False,separators=(',',':'))+';\n// newsletter-config:end',value,flags=re.S)
        return value
    results=[]
    for name in FILES:
        w=walk(json.loads((ROOT/name).read_text('utf8')))
        for n in w['nodes']:
            p=n['parameters']
            if p.get('url')==baseline['marketing_api_url']:p['url']=c['marketing_api_url']
            if n['type'].endswith('.googleFirebaseCloudFirestore'):
                p['projectId']=c['firestore_project']
                for k in ['users_collection','pages_collection','workspaces_collection']:
                    if p['collection']==baseline[k]:p['collection']=c[k];break
            if n['type'].endswith('.emailSend'):
                p['fromEmail']=c['brand_name']+' <'+c['sender_email']+'>'
                p['options']['replyTo']=c['reply_to']
                if c['archive_email']:p['options']['bccEmail']=c['archive_email']
                else:p['options'].pop('bccEmail',None)
        w['active']=False
        results.append((name,w))
    out=Path(out).resolve()
    if out==ROOT:raise ValueError('Choose a separate output directory')
    out.mkdir(parents=True,exist_ok=True)
    for name,w in results:(out/name).write_text(json.dumps(w,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    return [str(out/name) for name,_ in results]

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config',type=Path);parser.add_argument('--out',type=Path,default=ROOT/'configured')
    args=parser.parse_args()
    try:
        for p in configure(json.loads(args.config.read_text('utf8')),args.out):print(p)
    except (ValueError,TypeError,KeyError) as exc:parser.exit(2,str(exc)+'\n')
