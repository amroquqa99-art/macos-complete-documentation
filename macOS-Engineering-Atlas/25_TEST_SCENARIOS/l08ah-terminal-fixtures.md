# L08ah — Terminal reference fixtures (not executed)

Use a disposable account, synthetic text, local temporary directories and harmless mock commands. Capture macOS/app builds, active profile, shell exit state, process tree, window settings and accessibility observations. No real secrets or remote endpoints.

| ID | Procedure | Expected or question |
|---|---|---|
| AH1 | Choose a startup profile, then a saved group | Distinct startup configuration |
| AH2 | Configure default login shell and a known executable shell | Selection changes on a new session |
| AH3 | Open window/tab from a synthetic current directory; compare default/same options | Separate profile and directory inheritance |
| AH4 | Toggle tab shortcut option; open three tabs | Verify shortcut selection and conflict behavior |
| AH5 | Configure a harmless startup command, inside-shell toggle | Inspect invocation and environment; no inferred shell argv |
| AH6 | Exit with status 0, nonzero, and interrupted process under three exit settings | Distinct policy; capture signal-specific behavior |
| AH7 | Start synthetic foreground/background processes and exercise close confirmation | Observe exception handling, cancellation and actual termination |
| AH8 | Save and restore a group with two windows and tabs | Record layout, profile and startup behavior; do not infer exact geometry |
| AH9 | Compare restore-all-commands off/on with harmless commands only | Observe confirmation; unknown safety classifier |
| AH10 | Export/import a synthetic profile | Verify extension, settings round-trip and executable field handling |
| AH11 | Add marks and bookmarks to synthetic output | Capture selection, navigation, label and scrollback eviction |
| AH12 | Toggle Secure Keyboard Entry with a benign authorized input observer | Record visible toggle and actual OS restrictions; no real secrets |
| AH13 | Open Terminal from a Finder path-bar folder | Record path mapping and build availability |
| AH14 | Inspect documented paste protection using benign text only | Capture prompt if available; do not generate malicious commands or test evasion |

Candidate Linux model tests verify only our proposed close, exit and restoration policies. They do not run a PTY, execute a shell or prove Apple behavior. Directly read general, profile shell and secure-entry guides. Five other direct requests returned HTTP 429; indexed excerpts retained with scope. Reference measurements and independent review remain open.
