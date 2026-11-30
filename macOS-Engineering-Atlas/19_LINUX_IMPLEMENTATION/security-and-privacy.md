# ترجمة الأمان والخصوصية إلى Linux / Linux security-and-privacy translation

`INFERRED` — حدّدت المصادر حدود المسؤولية؛ لم تُجرَ مقارنة على مضيف محدّد. / Boundaries are sourced; no host comparison has been run.

| macOS capability / القدرة | Candidate / المرشح | Boundary / الحد |
|---|---|---|
| File encryption at rest | `service`: dm-crypt/LUKS plus a filesystem key mechanism | Encrypting a whole volume with a passphrase differs from a per-volume wrapped key hierarchy; the volume encryption key and the key-encryption key are separate objects. Do not claim Data Protection or TCC semantics. |
| Launch-time trust | `service`: distribution trust plus measured boot and a host trust store | A Linux host can require a vendor-trusted boot chain and signed packages, but has no Gatekeeper or notarization decision for a downloaded bundle. Treat as `incomplete`. |
| Malware protection | `service`: host AV plus offline scanning | A vendor can mirror the three layers (prevention, runtime blocking, remediation); XProtect signature delivery and update cadence are Apple-specific. |
| System-integrity write protection | `service` or `compositor`: read-only root plus MAC policy | Mandatory access control restricts writes to labeled resources; it does not reproduce SIP's protected paths or the Apple-signed updater exception. |
| App containment | `service`: Flatpak or Snap with bubblewrap, or a MAC policy | Portal-mediated access is a permission handshake, not kernel-enforced capability scoping of a sandbox profile. Containment must be re-measured per host release. |
| Consent for camera, microphone, screen | `service`: XDG portal plus PipeWire and its permission store | The portal grants a restricted PipeWire connection and its permission store gates roles. TCC decisions, indicators and attribution are Apple-specific. |
| Biometric authentication | `service`: fprintd or equivalent | Match target and template handling differ; no macOS LocalAuthentication policy contract. |
| Volume/trust state, kernel integrity, secure boot, security chips, macOS Security updates, Apple keychain sync | `incomplete` for Apple semantics | Verified boot, measured boot and integrity reporting exist on Linux; macOS security policy, the SSV seal, notarization and platform entitlements are `exclusive`. |
| Historical system-of-record differences | `unassessed` | Do not translate an Apple-branded security label into a generic Linux term without checking that host's own policy sources. |

Examples of dm-verity, measured boot and UEFI Secure Boot are illustrative host mechanisms for the `service` classes above; they are not cited as verified anchors in this file. Determine the exact mechanism, firmware mode and documentation revision on the target host before relying on it. / الأمثلة توضيحية وليست مرابط موثقة في هذا الملف.

Sources: [cryptsetup FAQ (LUKS concepts)](https://gitlab.com/cryptsetup/cryptsetup/-/wikis/FrequentlyAskedQuestions) · [Flatpak Sandbox Permissions](https://docs.flatpak.org/en/latest/sandbox-permissions.html) · [PipeWire Portal Access Control](https://docs.pipewire.org/page_portal.html) ·
[WirePlumber Client Access Control](https://pipewire.pages.freedesktop.org/wireplumber/policies/client_access.html) ·
[XDG Desktop Portal PipeWire module](https://flatpak.github.io/xdg-desktop-portal/docs/pipewire.html).