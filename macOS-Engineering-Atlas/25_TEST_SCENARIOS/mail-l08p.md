# Mail message and send boundaries — reference fixtures (not run)

Use synthetic messages and isolated test accounts. No actual third-party recipients or tracking pixels. Record build, provider, settings, timestamps, message IDs and observed network requests.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| P1 | Create Smart Mailbox with any/all predicates across two mailboxes | Matching messages displayed without relocation |
| P2 | Toggle Sent/Trash inclusion; delete Smart Mailbox | Source messages preserved |
| P3 | Recategorize test sender, then receive another message | Current and future messages affected; regional gating |
| P4 | Compare time-sensitive non-primary messages | Also displayed in Primary; classifier accuracy unknown |
| P5 | Reorder/disable rules with harmless local actions | Listed order, disabled rule retained; stop semantics unknown |
| P6 | Sync rules with inert attached sound/script fixture | Rule sync, attachments not available on second Mac; do not execute scripts |
| P7 | Combine search tokens, date and header predicates | All tokens match; compare ranking separately |
| P8 | Schedule a synthetic message to a test sink | Send Later mailbox; offline and sleep behavior unknown |
| P9 | Cancel within configurable Undo Send interval | Inspect actual queue and transport boundaries |
| P10 | Disable SMTP sink with retry enabled | Outbox retention/retry; timing unknown |
| P11 | Simulate lost final SMTP response and accepted response | Protocol responsibility distinct from recipient delivery; actual Mail behavior unknown |
| P12 | Compare private remote-content prefetch, blocking, and junk | Use controlled server, not real tracking; verify timing and IP exposure |
| P13 | Navigate search/rules/send UI with VoiceOver | Collect focus and labels; no asserted oracle |

The independent policy tests model query projection, local cancellation and submission uncertainty, not Apple Mail, SMTP transport, encryption or network privacy.
