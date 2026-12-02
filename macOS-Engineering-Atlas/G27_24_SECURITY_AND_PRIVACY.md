# G27-24 — Security, privacy and trust boundaries / الأمان والخصوصية وحدود الثقة

**Stable reference:** macOS 27.2.1 · build `26B131` · released 2026-11-09. Apple's security-release index was rechecked on 2026-12-02 and lists 27.2.1 as the latest stable macOS release found. This round distinguishes stable behavior from 27.3 beta 2 announcements; it does not claim a native Mac was captured or tested.

## 1. Why these must be separate subsystems

A visual permission switch is not a security boundary by itself. Preserve the distinctions:

| Boundary | Main question | Components |
|---|---|---|
| Boot authenticity | Which code was allowed to start, and on which hardware/OS policy? | Secure Boot, Recovery, SSV |
| System integrity | Which protected files or kernel structures can be modified? | SIP, KIP, SSV |
| Data confidentiality | Who can unlock protected storage and recover it? | FileVault, Keychain, Secure Enclave |
| Software trust | Who signed the code, was it notarized, and is its signature intact? | Code Signing, Notarization, Gatekeeper, XProtect |
| Runtime containment | Which files, devices and services may a process access? | App Sandbox, TCC, Full Disk Access |
| Consent and telemetry | What resource is being accessed, and which app can the user identify? | Camera/Microphone/Screen/Location permissions, Privacy Indicators, Control Center |
| Network exposure | Which inbound applications/services may accept connections? | Application Firewall |
| Elevated threat profile | Which app/site/message/device interactions are deliberately restricted? | Lockdown Mode |
| Background lifecycle | Can a closed UI app continue accessing data/sensors while work completes? | Background App Activity, Dock, Login Items |

Do not describe all of these as one "security mode", a single toggle, or one Linux service.

## 2. Release identity and beta isolation

- **Stable:** macOS 27.2.1 (26B131), 9 November 2026.
- **Future/beta track:** macOS 27.3 beta 2, announced 16 November 2026. Its new permission controls are not part of 26B131 and must not be used to describe today's stable UI.
- Apple describes the beta permission split as **System & App Protection Override** versus Accessibility, with per-app/per-folder grants, Ask Every Time, a transparency indicator when one app controls another, and preservation of already granted permissions during the beta transition.
- Any eventual 27.3 final release requires a fresh release-note check and its own reference captures. Never promote a beta claim into the stable branch without rechecking.

## 3. Stable security architecture

### Secure Boot, Startup Security and Recovery

On Apple silicon, trust begins in the Boot ROM. The boot chain verifies signed components and the selected OS's startup security policy; iBoot verifies the Signed System Volume seal before handing control to the kernel. Full Security is the default Apple-silicon policy; Reduced Security and Permissive Security are separate choices for special workflows. Policy belongs to an installed OS instance, not necessarily every OS on the disk.

The Startup Security Utility is reached through Recovery. Changing security policy is a high-impact operation and requires the proper hardware/recovery context and authorization. **No fixture in this project changes startup policy or enters a user's Recovery environment.**

Do not project Apple-silicon policy semantics onto all Intel Macs. T2 presence, Mac generation and installed OS determine the available boot/security chain. Secure Enclave is present on Apple silicon and Intel systems with T2; older Intel Macs without T2 do not have the same hardware boundary.

### SSV, SIP and KIP are different

- **Signed System Volume (SSV):** a cryptographic hash tree and signed root seal establish system-volume integrity; boot verifies the seal. APFS snapshots support rollback paths when updates fail.
- **System Integrity Protection (SIP):** restricts writes to protected system locations even for root. It is not merely a read-only root filesystem.
- **Kernel Integrity Protection (KIP):** an Apple-silicon memory/kernel protection; do not conflate it with SIP or SSV.

A read-only mount listing does not prove that an invalid SSV seal is rejected. A synthetic model is not a real boot-integrity test.

### FileVault and data recovery

Apple-silicon internal storage is hardware-encrypted even when FileVault is off. Enabling FileVault adds user-credential protection to access to the volume key. Removable storage does not automatically use the same hardware/Secure Enclave path.

FileVault recovery may use an Apple Account or a generated **24-character alphanumeric FileVault recovery key**. That key is not the same object as the Apple Account recovery key. Managed systems can have organization-specific recovery arrangements. Never place a real recovery key, password, credential prompt or personal file path into the atlas.

### Code signing, notarization, Gatekeeper and XProtect

These are four related but non-interchangeable steps:

1. **Code signing** establishes signer identity and detects modifications after signing; it does not guarantee that software is safe or vulnerability-free.
2. **Notarization** is Apple's distribution malware-checking/ticket workflow; it does not replace a valid signature.
3. **Gatekeeper** evaluates downloaded apps, plug-ins and installer packages, including developer identity, notarization and whether signed content changed; first-open approval and provenance are separate observable states.
4. **XProtect** participates in a layered defense model (prevent launch, block malware from running, remediate malware). Security-data updates can be independent of macOS point updates.

Do not treat a notarization ticket as a quality/security guarantee, nor a successful signature check as authorization to launch every downloaded app.

### App Sandbox, TCC, Keychain and Secure Enclave

- **App Sandbox** restricts default process access. User-selected resources, App Groups and security-scoped bookmarks are separate grant paths. POSIX ACLs and mandatory access controls may still deny a requested operation.
- A **security-scoped bookmark** preserves a user-granted resource scope across app launches only when the application resolves it and follows the documented start/use/stop access lifecycle. Stale bookmarks require refresh. A bookmark is not a global filesystem capability.
- **TCC** is resource- and application-identity-scoped. Camera, microphone, screen/system-audio recording, accessibility, location and other categories are distinct. An allow in one category never implies allow in another.
- **Keychain ACLs** identify which applications and operations may access a protected item; some operations can require user presence or biometric authentication. Never log secret values.
- **Secure Enclave** is an isolated hardware boundary. An application receives an authentication result, not raw biometric material. Do not claim that a Mac/iPhone mirroring session forwards biometric sensors to the remote app.

### Permission categories and privacy indicators

The macOS 27 Privacy & Security settings guide includes multiple distinct categories, such as Location Services, Calendar, Reminders, Accessibility, App Management, Automation, Bluetooth, Camera, Developer Tools, Files & Folders, Microphone, and Screen & System Audio Recording.

A first-use permission request is a consent interaction; the later settings page is a separate management interaction. Capture both, plus denial, cancellation, revocation and resource use after revocation. Screen & System Audio Recording can distinguish screen-plus-audio from audio-only access.

Apple documents resource-specific indicators:
- Orange: microphone.
- Green: camera.
- Purple: system audio recording.
- Arrow: location use.

Only one privacy dot is displayed at a time. Control Center may attribute active use to an application. The indicator is not a complete activity inventory and does not prove that a particular file/sensor operation succeeded.

Location Services can be disabled globally or per app/system service. Significant Locations are encrypted. Do not capture or store real GPS coordinates, contact identities, messages or personal data in reference fixtures.

### Background activity after Quit

A closed window, Quit action, process termination and background-task completion are separate states. In macOS 27, an application may continue running after its UI is quit to complete work; a notification and Dock indication may disclose this. Background activity can retain access to previously granted sensor or personal-data resources. Login Items & Extensions separately controls open-at-login and background activity. A Dock dot alone is not evidence of which resource a process is using.

### Application Firewall

The built-in macOS Application Firewall controls **incoming** connection acceptance for applications/services. It is not proof of outbound filtering, router policy, packet inspection or network-wide protection.

Document separately:
- firewall enabled/disabled;
- block-all-incoming behavior and essential exceptions;
- per-app/per-service allow/deny rules;
- first inbound connection prompt;
- sharing service creating a listener/port;
- special treatment of system or signed software.

A display name is not a durable app identity. A proposed rule is not active until the settings write succeeds. Dismissing a prompt is not consent. The Linux target's actual firewall backend has not been inspected; do not assume Fedora uses a particular firewalld/nftables configuration and do not write rules in this research task.

### Lockdown Mode

Lockdown Mode is an optional extreme-protection profile for people at risk of highly sophisticated targeted attacks. It deliberately restricts some apps, websites, messages, connections and accessories. On Mac the enable/disable workflow requires a restart. Safari site exclusions are explicit exceptions, not harmless theme preferences. macOS 27 documents contact customization; removing an exclusion restores the normal restrictions.

Do not turn it on for a user's daily machine during documentation. Test only on a disposable reference system. A Linux hardened profile may implement independently documented controls, but must not claim to be Apple's Lockdown Mode.

### Full Disk Access and least privilege

Full Disk Access is an existing broad permission. Apple's explicit warning about the ability to read, change, delete or export protected user information (including Messages, email, photos/video and data belonging to other user accounts) was published in the 27.3 beta material reviewed for this round; treat that particular warning text as beta-scoped, not as a new 27.2.1 UI. The permission itself is not equivalent to choosing one file in an Open dialog or granting Screen Recording.

**Agent architecture decision:** never request Full Disk Access by default for an AI agent. Prefer per-operation user consent, explicitly selected files/folders, narrow portal grants and an auditable data boundary. This is our least-privilege engineering recommendation derived from the documented risk, not a claim that Apple has an AI-agent-specific policy.

## 4. macOS 27.3 beta 2 — future track only

The following remain isolated under `BETA_27_3_ONLY` fixture scope:
- per-folder Full Disk Access grants;
- per-app System & App Protection Override;
- Ask Every Time for permission;
- a transparency indicator when one application controls another;
- preservation of existing grants during the beta transition.

No beta behavior is part of the stable 26B131 acceptance baseline. The final 27.3 release and any UI changes must be independently verified before promotion.

## 5. Fedora/Linux translation boundary

| Apple behavior | Candidate Linux mechanism | Boundary that must remain explicit |
|---|---|---|
| FileVault | LUKS/dm-crypt | Whole-volume passphrase/key hierarchy is not FileVault's per-volume/user-key design. |
| Gatekeeper/notarization | Distribution trust, package signature verification, measured boot | No identical Apple notarization ticket or Gatekeeper decision. |
| SSV/SIP/KIP | Read-only root, Secure Boot, MAC/SELinux, verified boot | These are different mechanisms; no direct policy or updater equivalence. |
| App Sandbox | Flatpak/bubblewrap, Snap or MAC profile | Portal consent is not the same as kernel entitlement enforcement. |
| TCC resource consent | XDG Desktop Portal + PipeWire and portal permission store | Resource-scoped consent candidate; identity, prompts, indicators and persistence must be measured on target. |
| Keychain/Secure Enclave | Secret Service/KWallet, TPM2, fprintd | No Secure Enclave or Apple Keychain ACL parity. Do not expose biometric templates. |
| Full Disk Access | User-selected folders/files, portals, narrow Polkit action | Never use broad root access as a substitute for scoped user consent. |
| Lockdown Mode | A separately named hardened profile | No claim of Apple's platform mitigations; document each restriction and recovery action. |
| Application Firewall | Host's active firewall manager (possibly firewalld/nftables) | Probe current backend, interfaces, zones and services before implementation; no target host probe has been performed. |

**No live host changes were made.** No firewall rules, FileVault, Secure Boot, SIP, TCC or app permissions were modified.

## 6. Fixtures and acceptance

The [machine-readable contract](23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json) contains 53 proposed fixtures:
- 47 for the stable 27.2.1/26B131 documentation target;
- 1 synthetic-only SSV failure model (not an actual boot mutation);
- 4 macOS 27.3 beta-only permission migration tests;
- 1 policy-review-only least-privilege agent architecture case.

All 53 are `NOT_RUN`; zero reference tests, zero target tests, zero accepted results. Use disposable accounts, synthetic resources and explicit restore procedures. Never capture passwords, recovery keys, personal location, contact contents or user documents.

## 7. Primary source directory

| Source ID | Apple source | Access status | Version scope | Supported evidence |
|---|---|---|---|---|
| `g27-24.security-releases` | [Apple source](https://support.apple.com/en-us/100100) | INDEXED | current release index; checked 2026-12-02 | Apple security releases page reports macOS 27.2.1 as the latest macOS version on 2026-12-02; page lists release dates and security bulletins. |
| `g27-24.release-27-2-1` | [Apple source](https://developer.apple.com/news/releases/release-20261109d/) | INDEXED | stable release identity; no later stable build found on 2026-12-02 | Apple Developer identifies macOS 27.2.1 (26B131), dated November 9, 2026. |
| `g27-24.privacy-settings-27` | [Apple source](https://support.apple.com/en-gb/guide/mac-help/mchl211c911f/27/mac/27) | INDEXED | macOS 27 user guide; page snippet indexed | Privacy & Security settings categories include Location Services, Calendars, Reminders, Accessibility, App Management, Automation, Bluetooth, Camera and Developer Tools. |
| `g27-24.share-permissions-27` | [Apple source](https://support.apple.com/en-ie/guide/mac-help/mchl2b29231a/27/mac/27) | INDEXED | macOS 27 user guide; page snippet indexed | Apps request access to user data, location, camera and microphone; users can later change permissions in Privacy & Security. |
| `g27-24.location-services-27` | [Apple source](https://support.apple.com/en-ie/guide/mac-help/mh35873/27/mac/27) | INDEXED | macOS 27 user guide; page snippet indexed | Location Services can be enabled globally and per app/system service; Significant Locations are encrypted; menu-bar arrow indicates active location use. |
| `g27-24.screen-audio-recording-27` | [Apple source](https://support.apple.com/en-euro/guide/mac-help/mchld6aa7d23/27/mac/27) | INDEXED | macOS 27 user guide; page snippet indexed | Screen & System Audio Recording permissions are configurable per app; user can authorize screen plus audio or audio only. |
| `g27-24.media-capture-authorization` | [Apple source](https://developer.apple.com/documentation/bundleresources/requesting-authorization-for-media-capture-on-macos) | INDEXED | Developer API guidance; page snippet indexed | Camera and microphone require explicit per-app authorization; initial response is remembered, subsequent requests do not necessarily show the same first-use alert. |
| `g27-24.privacy-indicators-27` | [Apple source](https://support.apple.com/en-ca/guide/mac-help/mchl50f94f8f/27/mac/27) | INDEXED | macOS 27 user guide; page snippet indexed | Orange microphone, green camera, purple system-audio recording and location arrow; one privacy dot at a time; Control Center can attribute active use to apps. |
| `g27-24.lockdown-overview` | [Apple source](https://support.apple.com/en-gb/105120) | DIRECT_TEXT | current support article; Mac, iOS and iPadOS coverage | Lockdown Mode is optional, extreme protection for people at risk of highly sophisticated targeted attacks; it deliberately limits apps, websites and features. |
| `g27-24.lockdown-mac-27` | [Apple source](https://support.apple.com/en-ie/guide/mac-help/ibrw66f4e191/27/mac/27) | INDEXED | macOS 27 user guide; page snippet indexed | Mac Lockdown Mode is enabled/disabled through Privacy & Security and requires restart; Mac supports website exclusions and, in OS 27, contact customization. |
| `g27-24.filevault-platform-security` | [Apple source](https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/1/web/1) | DIRECT_TEXT | Apple Platform Security; published January 28, 2026 | FileVault uses AES-XTS for volume encryption; Apple silicon internal storage has hardware encryption even when FileVault is off, while FileVault adds user-credential protection to key access; removable media differs. |
| `g27-24.filevault-recovery-options` | [Apple source](https://support.apple.com/en-gb/guide/mac-help/mh35881/mac) | INDEXED | Mac user guide; page snippet indexed | FileVault can use Apple Account recovery or a generated recovery key; managed Macs may use organization recovery arrangements. |
| `g27-24.filevault-login-recovery` | [Apple source](https://support.apple.com/en-us/102633) | INDEXED | support article; retrieved 2026-12-02 | A FileVault recovery key is a 24-character alphanumeric code and is distinct from an Apple Account recovery key; on macOS Tahoe 26 or later it may be retrievable through Passwords on another signed-in device when configured. |
| `g27-24.startup-security-deployment` | [Apple source](https://support.apple.com/guide/deployment/startup-security-dep5810e849c/1/web/1.0) | INDEXED | Apple Platform Deployment; page snippet indexed | Apple silicon startup security policies are configured per installed OS; changing critical security settings requires Recovery/physical presence; deployment also describes Recovery Lock. |
| `g27-24.startup-security-settings` | [Apple source](https://support.apple.com/en-euro/guide/mac-help/mchl768f7291/mac) | INDEXED | Mac user guide; page snippet indexed | Apple silicon defaults to Full Security; Reduced Security is required for legacy kernel extensions; policy changes are made in Startup Security Utility from Recovery. |
| `g27-24.signed-system-volume` | [Apple source](https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web) | DIRECT_TEXT | Apple Platform Security; page directly opened | SSV uses cryptographic hashes and a signed root seal to verify system content at read/boot; APFS snapshots support rollback when updates fail. |
| `g27-24.system-integrity-protection` | [Apple source](https://support.apple.com/en-ca/guide/security/secb7ea06b49/web) | INDEXED | Apple Platform Security; page snippet indexed | SIP uses mandatory access controls to restrict critical system paths even for root; Apple silicon Kernel Integrity Protection is a separate protection. |
| `g27-24.gatekeeper-runtime` | [Apple source](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web) | DIRECT_TEXT | Apple Platform Security; page directly opened | Gatekeeper evaluates downloaded apps, plug-ins and installer packages for identified developer, notarization and unchanged signature; it also tracks provenance and requests first-open user approval. |
| `g27-24.malware-defense` | [Apple source](https://support.apple.com/en-lamr/guide/security/-sec469d47bd8/web) | DIRECT_TEXT | Apple Platform Security; page directly opened | Apple describes three malware-defense layers: prevent launch, block malware from running, and remediate malware; XProtect participates in block/remediation. |
| `g27-24.secure-enclave` | [Apple source](https://support.apple.com/en-gb/guide/security/sec59b0b31ff/web) | DIRECT_TEXT | Apple Platform Security; page directly opened | Secure Enclave is an isolated hardware subsystem; Apple silicon Macs and Intel Macs with T2 have it, but older Intel Macs without T2 do not. |
| `g27-24.app-sandbox` | [Apple source](https://developer.apple.com/documentation/Security/accessing-files-from-the-macos-app-sandbox) | INDEXED | Apple Developer documentation; page snippet indexed | App Sandbox restricts default file access, with user-selected documents, app groups and security-scoped bookmarks; POSIX ACL and mandatory access controls can still deny operations. |
| `g27-24.security-scoped-bookmarks` | [Apple source](https://developer.apple.com/documentation/security/accessing-files-from-the-macos-app-sandbox?changes=_4) | INDEXED | Apple Developer documentation; page snippet indexed | A security-scoped bookmark persists user-authorized access across app relaunch; resolve, start access, use and stop access; stale bookmarks must be refreshed. |
| `g27-24.keychain-acl` | [Apple source](https://developer.apple.com/documentation/security/access-control-lists) | INDEXED | Apple Developer documentation; page snippet indexed | macOS Keychain ACLs specify which apps and operations may access a protected item; lack of matching permission denies access; ACL evaluation is associated with Secure Enclave protection. |
| `g27-24.firewall-guide-27` | [Apple source](https://support.apple.com/en-gb/guide/mac-help/mh34041/27/mac/27) | INDEXED | macOS 27 user guide; page snippet indexed | macOS firewall controls unwanted incoming connections; sharing services can open specific ports, and some signed/system software may be allowed separately. |
| `g27-24.firewall-settings-27` | [Apple source](https://support.apple.com/en-gb/guide/mac-help/-mh11783/27/mac/27) | INDEXED | macOS 27 user guide; page snippet indexed | Firewall settings support block-all-incoming, service/app allow/deny list and per-app connection choices; some system/signed services may not appear in the list. |
| `g27-24.firewall-platform-security` | [Apple source](https://support.apple.com/en-ae/guide/security/seca0e83763f/web) | INDEXED | Apple Platform Security; page snippet indexed | Apple describes application firewall controls for incoming connections, built-in software, signed downloaded software, user rules and stealth behavior. |
| `g27-24.background-activity-27` | [Apple source](https://support.apple.com/en-us/125671) | INDEXED | macOS 27 support article; published September 14, 2026 | In macOS 27 an app may continue running after quit; first occurrence can notify, Dock hover explains it, and background app activity can retain sensor or personal-data access. |
| `g27-24.login-items-27` | [Apple source](https://support.apple.com/en-il/guide/mac-help/mh15189/27/mac/27) | INDEXED | macOS 27 user guide; page snippet indexed | Login Items & Extensions controls open-at-login and background app activity; background work can update or sync when the UI app is closed. |
| `g27-24.full-disk-access-warning` | [Apple source](https://support.apple.com/en-us/149699) | INDEXED_BETA_ONLY | macOS 27.3 future/beta article; not 27.2.1 behavior | Apple explains that Full Disk Access can read/change/delete/export files across the Mac and other user accounts; new granular options are explicitly macOS 27.3 beta scope. |
| `g27-24.device-control-beta` | [Apple source](https://developer.apple.com/news/?id=oqng0zjk) | DIRECT_TEXT_BETA_ONLY | macOS 27.3 beta 2 only; future behavior | November 16 announcement describes macOS 27.3 beta 2: split Device Control/Data Access into System & App Protection Override and Accessibility; per-app/per-folder grants, Ask Every Time, transparency indicator, and retention of already-granted permissions. |
| `g27-24.code-signing-services` | [Apple source](https://developer.apple.com/documentation/security/code-signing-services) | INDEXED | Apple Developer documentation; page snippet indexed | Code signing certifies publisher identity and detects post-signing changes; it does not guarantee software is vulnerability-free or safe. |
| `g27-24.notarization` | [Apple source](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution?changes=_9) | INDEXED | Apple Developer documentation; page snippet indexed | Notarization requires valid Developer ID signatures, hardened runtime and secure timestamps; a notarization ticket does not replace code signing. |
| `g27-24.macos-security-overview` | [Apple source](https://developer.apple.com/documentation/security) | INDEXED | Apple Developer documentation; page snippet indexed | Apple Security framework separates identity/authentication, resource authorization, data protection and code validity; developers should prefer high-level security APIs over custom cryptography. |

[Global source/claim registry](SOURCES.json) · [Component evidence graph](21_EVIDENCE_LIBRARY/g27-component-evidence.json) · [Typed evidence graph](21_EVIDENCE_LIBRARY/g27-typed-evidence.json) · [Security fixtures](25_TEST_SCENARIOS/security-privacy.md)

**Acceptance remains OPEN.** Native reference captures, prompt geometry, exact wording, focus order, animation timing, Fedora host capability probes, independent review and 26B131 runtime behavior are still missing. The existing D_AI core/research protocols inform the record format; the D_AI mission runtime was not connected or invoked.
