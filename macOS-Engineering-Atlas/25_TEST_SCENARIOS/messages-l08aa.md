# Messages L08aa — lifecycle reference fixtures (not run)

Use synthetic messages, consenting disposable accounts and test devices. Record OS/app build, transport, server and client timestamps, recipient compatibility, sync state and acknowledgement events. Do not send to real contacts or assume retraction guarantees confidentiality.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| AA1 | Attempt iMessage retraction at 119, 120 and 121 seconds | Two-minute window; exact boundary and server clock unknown |
| AA2 | Edit at 899, 900 and 901 seconds; attempt sixth edit | Fifteen-minute window and five-edit cap; exact boundary unknown |
| AA3 | Inspect previous versions and edit notice on both supported clients | Revision history visible to both parties |
| AA4 | Compare older recipient client | Original may remain after unsend; edit follow-up |
| AA5 | Attempt edit and retract via SMS/MMS/RCS and mixed group | Unsupported on those transports; mixed-group update scope to measure |
| AA6 | Schedule at 13, 14 and 15 days | Fourteen-day horizon; exact boundary and offline Mac behavior unknown |
| AA7 | Cancel scheduled message before deadline; compare server acknowledgement | Documented cancellation; race behavior unknown |
| AA8 | Delete message locally with Messages in iCloud disabled/enabled | Recipient transcript unchanged; enabled own devices sync deletion |
| AA9 | Recover recently deleted message around 30-day boundary | Recovery window; cloud retention after 40 days documented, exact clocks unknown |
| AA10 | Retract message and inspect Recently Deleted | Not recoverable via ordinary deletion recovery |
| AA11 | Play audio; compare saved/unsaved after two minutes | Unsaved expiry; actual timer behavior unknown |
| AA12 | Set finite Keep Messages policy in disposable account | Old conversations and attachments removed |
| AA13 | Select multiple attachments in one category | Bulk deletion scope; independently saved files to inspect |
| AA14 | Configure forwarding with paired test iPhone and Mac | Same account and iMessage requirements; carrier capabilities separate |
| AA15 | Pin/unpin, jump to first unread and bulk mark unread | Sidebar organization and navigation; layout/focus unknown |
| AA16 | Observe keyboard and VoiceOver behavior during lifecycle actions | Record focus, announcements and animations; no asserted oracle |

Candidate Python tests validate local policy decisions only. No Apple service, real SMS transport, message scheduling server, or empirical macOS test is run.
