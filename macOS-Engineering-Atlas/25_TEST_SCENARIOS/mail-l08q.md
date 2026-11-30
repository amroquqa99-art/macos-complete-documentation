# Mail L08q — reference fixtures (not run)

Use disposable accounts and synthetic messages/attachments. Record OS/app build, account provider, mailbox/message identities, settings and source/target hashes. Do not upload private files or send to third parties.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| Q1 | Preview image and single-page PDF, switch icon/inline | Preview and presentation controls; focus unknown |
| Q2 | Save attachment to configured directory | Saved copy exists; collision handling unknown |
| Q3 | Remove attachment from disposable IMAP message after saving copy | Message retained with annotation; server attachment removed; saved copy retained |
| Q4 | Compare automatic download preferences | Account-specific policy; cache eviction unknown |
| Q5 | Compare iCloud and other provider Mail Drop prompts | Account and consent differences |
| Q6 | Inspect Mail Drop limits with synthetic metadata, without large uploads | 5 GB attachment support, 1 TB service quota, 30-day download window; exact byte thresholds unknown |
| Q7 | Expand thread and toggle chronology | Grouping and display preferences; actual threading algorithm unknown |
| Q8 | Archive thread spanning Inbox and another mailbox | Only current-mailbox members affected |
| Q9 | Wait for follow-up on unanswered synthetic message | Documented three-day suggestion; eligibility and clock details unknown |
| Q10 | Flag VIP sender and inspect inbox thread | VIP smart projection |
| Q11 | Disable local junk filter with provider filtering active | Server filtering may still apply |
| Q12 | Toggle local junk-before-rules; reset learned filter on disposable profile | Order configurable; learned criteria removed |
| Q13 | Mark blocked mail while retaining Inbox | Banner and blocked status |
| Q14 | Import synthetic mbox and export twice | Separate Import mailbox; unique export path |
| Q15 | Drag conversation to desktop | Separate EML files; raw fidelity unknown |
| Q16 | Compare header references, duplicate subjects, missing IDs | RFC identity fields; observe Apple grouping separately |
| Q17 | Navigate attachment and conversation controls with VoiceOver | Record focus/labels; no asserted oracle |

Candidate tests model archival scope, destructive-operation authorization and export naming. No server operations, actual attachment preview, filtering, upload or import are implemented.
