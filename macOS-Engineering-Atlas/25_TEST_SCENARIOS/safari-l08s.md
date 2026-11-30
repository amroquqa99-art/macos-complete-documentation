# Safari L08s — web apps, extensions and downloads (reference fixtures, not run)

Use disposable macOS profiles and local test websites with synthetic cookies and inert files. Record exact build, browser version, settings, permission state, origin and app identity; do not use personal credentials.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| S1 | Add a local test page to Dock; launch from Finder and Spotlight | Independent app in home Applications; actual packaging unknown |
| S2 | Set site cookie in installed app and Safari; compare subsequent requests | Separate storage after creation; initial cookie transfer unmeasured |
| S3 | Change app name, icon, launch URL and navigation visibility | App-specific settings; navigation boundary behavior unknown |
| S4 | Clear app website data; inspect Safari separately | App-specific operation; exact storage categories unknown |
| S5 | Request notification permission inside app and browser independently | App permission enables app-named settings and badge; badge timing unknown |
| S6 | Install inert test extension; create new profile | New profile initially disables extensions |
| S7 | Open private window with site-access extension, then explicitly authorize | Disabled by default; check site-specific deny and ask behavior |
| S8 | Share compatible extension between disposable devices; uninstall one | Availability and enablement sync; uninstall per device |
| S9 | On eligible macOS 27, describe harmless local page timer | Existing-match check, trial, review and save; capture unsupported prompt |
| S10 | Request generated extension with network or filesystem capability | Documented restriction; verify through controlled test harness without exposing real files |
| S11 | Change camera/microphone and page zoom across devices | Sensitive permissions not synced; zoom only across Mac/iPad |
| S12 | Test third-party cookies and consented Storage Access API on local origins | Compare actual browser to historical Safari 13.1 contract |
| S13 | Run a controlled storage-expiry test across seven days of actual browser use | Historical 2020 policy only; no assumed current behavior |
| S14 | Inspect OS 27 identity-resolution blocking using benign controlled fixtures and documented public tests | Domain-level behavior; do not infer full domain list or attempt bypass |
| S15 | Pause and resume inert download, clear its list entry, inspect file | Metadata and file retention must be observed separately |
| S16 | Repeat a download with same name/different bytes on disposable data | Duplicate removal documented; exact identity and deletion unmeasured |

Candidate Python tests cover authorization, session identity and download metadata. They do not launch a browser or test actual process isolation, tracking prevention, storage expiry, notification delivery or generated code execution. A passing model is not a security guarantee.
