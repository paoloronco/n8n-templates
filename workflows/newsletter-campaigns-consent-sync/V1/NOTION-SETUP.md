# Notion workspace setup

Create six data sources named Campaigns, Settings, Contacts, Deliveries, Rules and Templates. Share them with the Notion integration. Preserve the property labels and types below, including accents and capitalization. Data source IDs go in config.json.

Settings contains exactly one row. Its Campagna di prova relation points to Campaigns. Begin with PREVIEW, one consented test contact and explicit caps. Each source has exactly one title property.

## Campaigns

| Internal field | Notion property | Type |
| --- | --- | --- |
| campaign_id | ID campagna | rich_text |
| status | Stato | select |
| scheduled_at | Data invio | date |
| subject | Oggetto | rich_text |
| body_text | Testo email | rich_text |
| cta_label | Testo pulsante | rich_text |
| cta_url | Link pulsante | url |
| segment | Segmento | select |
| locale | Lingua | select |
| priority | Priorità | number |
| min_gap_days | Intervallo minimo giorni | number |
| max_recipients | Massimo destinatari | number |
| max_per_run | Invii per esecuzione | number |
| template_key | Modello | rich_text |
| body_html | HTML personalizzato | rich_text |
| idea | Idea per AI | rich_text |
| approved_by | Approvata da | rich_text |
| approved_at | Approvata il | rich_text |
| sent_at | Inviata il | rich_text |
| updated_at | Aggiornata il | rich_text |
| recipient_ids | Pubblico confermato | rich_text |
| chat_session_id | Sessione chat | rich_text |
| _name | Campagna | title |
| subject_it | Oggetto IT | rich_text |
| body_text_it | Testo email IT | rich_text |
| cta_label_it | Testo pulsante IT | rich_text |
| subject_fr | Oggetto FR | rich_text |
| body_text_fr | Testo email FR | rich_text |
| cta_label_fr | Testo pulsante FR | rich_text |
| subject_es | Oggetto ES | rich_text |
| body_text_es | Testo email ES | rich_text |
| cta_label_es | Testo pulsante ES | rich_text |
| subject_pt | Oggetto PT | rich_text |
| body_text_pt | Testo email PT | rich_text |
| cta_label_pt | Testo pulsante PT | rich_text |
| subject_de | Oggetto DE | rich_text |
| body_text_de | Testo email DE | rich_text |
| cta_label_de | Testo pulsante DE | rich_text |

## Contacts

| Internal field | Notion property | Type |
| --- | --- | --- |
| contact_id | ID contatto | title |
| email | Email | email |
| locale | Lingua | rich_text |
| consent | Consenso | checkbox |
| consent_at | Consenso il | rich_text |
| consent_source | Fonte consenso | rich_text |
| consent_version | Versione consenso | rich_text |
| created_at | Creato il | rich_text |
| last_active_at | Ultima attività | rich_text |
| page_empty | Pagina vuota | checkbox |
| plan | Piano | rich_text |
| legacy_sent | Invii legacy | rich_text |
| last_marketing_at | Ultima email marketing | rich_text |
| suppressed | Bloccato | checkbox |
| suppression_reason | Motivo blocco | rich_text |
| deleted_at | Eliminato il | rich_text |
| resend_sync_status | Stato sync Resend | rich_text |
| resend_sync_error | Errore sync Resend | rich_text |
| resend_sync_at | Sync Resend il | rich_text |
| updated_at | Aggiornato il | rich_text |

## Deliveries

| Internal field | Notion property | Type |
| --- | --- | --- |
| delivery_key | Chiave invio | title |
| contact_id | ID contatto | rich_text |
| email | Email | email |
| source_type | Origine | rich_text |
| rule_id | ID regola | rich_text |
| campaign_id | ID campagna | rich_text |
| status | Stato | select |
| attempt_count | Tentativi | number |
| claimed_at | Prenotato il | rich_text |
| attempted_at | Tentato il | rich_text |
| sent_at | Inviato il | rich_text |
| completed_at | Completato il | rich_text |
| provider_id | ID provider | rich_text |
| error | Errore | rich_text |
| unsubscribe_token | Token disiscrizione | rich_text |

## Rules

| Internal field | Notion property | Type |
| --- | --- | --- |
| rule_id | ID regola | title |
| enabled | Attiva | checkbox |
| priority | Priorità | number |
| trigger | Evento | select |
| after_days | Dopo giorni | number |
| template_key | Modello | rich_text |
| send_once | Una sola volta | checkbox |
| repeat_days | Ripeti dopo giorni | number |
| min_gap_days | Intervallo minimo giorni | number |

## Templates

| Internal field | Notion property | Type |
| --- | --- | --- |
| template_key | Chiave modello | rich_text |
| locale | Lingua | select |
| subject | Oggetto | rich_text |
| body_html | HTML | rich_text |
| cta_label | Testo pulsante | rich_text |
| cta_url | Link pulsante | url |
| unsubscribe_label | Testo disiscrizione | rich_text |
| approved | Approvato | checkbox |
| _name | Modello | title |

## Settings

| Internal field | Notion property | Type |
| --- | --- | --- |
| _name | Pannello | title |
| send_mode | Modalità | select |
| test_campaign_id | Campagna di prova | relation |
| test_recipient_email | Destinatario test | email |
| max_emails_per_run | Invii per esecuzione | number |
| max_emails_per_day | Invii al giorno | number |
| default_min_gap_days | Intervallo minimo giorni | number |
| timezone | Fuso orario | rich_text |

## Values and starter records

- Settings Modalità: PAUSED, PREVIEW, TEST, LIVE. Suggested initial caps: 1 per run, 5 per day, 7 days minimum gap; timezone Europe/Rome.
- Campaigns Stato: idea, review, approved, sending, sent. AI saves review drafts. Start sample content in review.
- Campaigns Lingua and Templates Lingua: en, it, fr, es, pt, de. A partial campaign translation falls back entirely to English.
- Deliveries Stato: claimed, sent, failed, skipped, skipped_unsubscribed. The workflow writes these states.
- Campaigns Segmento: all, free, starter, pro, agency, page_empty, inactive_7d, inactive_30d. Review supported segments in the selection nodes before adding custom values.
- Rules Evento: signup, account_age, page_empty, inactive (see the rule selection code for the exact timing semantics). Keep Attiva unchecked until the related template has been approved.
- Templates Approvato must be checked before lifecycle use. HTML is operator-reviewed content; the generic wrapper adds the configured brand, CTA and unsubscribe footer to fragments.

No subscriber data is bundled. Create test contacts only through a canonical source with explicit consent; do not import real mailing lists merely to test this package.
