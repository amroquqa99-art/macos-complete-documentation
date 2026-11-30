# Messages L08ab — reference fixtures (not run)

Use consenting disposable accounts, synthetic messages and test devices. Record OS/app builds, transport, membership, permissions, timestamps and observed client/server state. Do not send real spam reports; use a controlled mock or authorized test endpoint.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| AB1 | Attempt member addition to a one-to-one and group chat | Group-only operation |
| AB2 | Attempt member removal and leaving with two versus three other participants | Minimum three others; transport and concurrency restrictions unmeasured |
| AB3 | Add/remove participant while collaborating on test document | Separate document permission review |
| AB4 | Set per-contact read receipts, then toggle global preference both ways | Individual overrides persist |
| AB5 | Observe own receipt setting and other participant's setting | Cannot change other person's preference |
| AB6 | Create poll with 12 choices, attempt thirteenth | Documented maximum |
| AB7 | Vote for multiple choices, deselect, add choice | Independent toggle; added choice initially unvoted |
| AB8 | Inspect Poll Details and older recipient fallback | Vote details and informational fallback |
| AB9 | Inspect report-spam availability before/after reply | Not offered after reply; report and block distinct |
| AB10 | Mark synthetic false positive Not Spam | Returns to conversation list |
| AB11 | Block disposable contact; inspect other apps | Cross-app scope, propagation delay unknown |
| AB12 | Compare inline and private reply | Group visibility versus individual conversation |
| AB13 | Mark unknown sender known | Future screening classification changes |
| AB14 | Mute thread and inspect mention/unknown settings | Distinct controls; delivery rules unmeasured |
| AB15 | Send effect to unsupported test client | Text fallback; animation parameters unknown |
| AB16 | Schedule and modify online, inspect dashed bubble and disconnected client | Server-held schedule, online modification requirement |
| AB17 | Navigate these controls with keyboard and VoiceOver | Record focus and announcements; no measured oracle |

The policy model below is independent, not an implementation of iMessage or its services.
