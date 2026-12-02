# `security.lockdown-mode` — Lockdown Mode

## Identity and intent / الهوية والهدف

Lockdown Mode is an optional extreme-protection mode for people who may be personally targeted by sophisticated attacks. It intentionally limits some apps, websites, messages, attachment types, connections and services to reduce attack surface. It is not a general performance mode, an ordinary privacy toggle or a mandatory default for every account.

## Mac workflow

1. Open System Settings → Privacy & Security → Lockdown Mode.
2. Choose Turn On and confirm.
3. Restart when requested; the mode is not represented as active merely because the toggle was clicked.
4. To turn it off, use the same settings surface and restart to complete the transition.
5. Safari website exclusions are explicit exceptions; a website excluded from the restrictions no longer receives those Lockdown Mode protections.
6. macOS 27 adds contact customization. A contact exclusion removes the relevant message restrictions for that contact; removing the contact restores the restrictions. Contact identity changes can reset the exclusion.

Exclusions deliberately reduce protection and must be visible, scoped and reversible. Do not silently create exclusions or copy them to another device.

## Additional constraints

Apple documents that an Apple-silicon Mac laptop may require the Mac to be unlocked and explicit user approval before connecting an accessory while Lockdown Mode is active. Non-secure Wi-Fi auto-join is restricted. Configuration-profile installation and new MDM enrollment are also constrained. Exact behavior depends on platform and OS generation; do not generalize iPhone/iPad behavior to Mac without checking the Mac-specific guide.

## Linux translation boundary

A Linux implementation may offer a separately named hardened profile, but it must not claim Apple Lockdown Mode parity. It should declare exact restrictions (network, USB, browser content, messaging, remote automation and profiles), require explicit consent, show active exclusions, and make recovery/disable procedures clear. It cannot reproduce Apple's closed platform mitigations.

## Fixtures

Use a disposable test Mac and synthetic contact/site data. Capture confirmation, restart boundary, active state, per-site exception and contact exception independently. Never enable this mode on the user's daily machine as part of research.

**Acceptance:** OPEN. No native reference capture or measured visual state.

## G27-24 — Security and privacy evidence

- `g27-24.lockdown-purpose`: Lockdown Mode is optional extreme protection for people who may face highly sophisticated targeted attacks; it deliberately restricts some apps, websites, messages and features and is not a normal default theme setting. **Sources:** [g27-24.lockdown-overview](https://support.apple.com/en-gb/105120) · [g27-24.lockdown-mac-27](https://support.apple.com/en-ie/guide/mac-help/ibrw66f4e191/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.lockdown-lifecycle`: On Mac, Lockdown Mode is enabled and disabled in Privacy & Security and requires a restart; website exceptions can be managed in Safari. Model restart and exclusion as explicit state transitions. **Sources:** [g27-24.lockdown-overview](https://support.apple.com/en-gb/105120) · [g27-24.lockdown-mac-27](https://support.apple.com/en-ie/guide/mac-help/ibrw66f4e191/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.lockdown-contacts`: Contact exclusions are documented as requiring OS version 27 or later. Removing an exclusion restores the normal messaging restrictions; changing contact identifiers can reset the exclusion. **Sources:** [g27-24.lockdown-overview](https://support.apple.com/en-gb/105120) · [g27-24.lockdown-mac-27](https://support.apple.com/en-ie/guide/mac-help/ibrw66f4e191/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.future-granular-access`: macOS 27.3 beta 2 proposes per-folder Full Disk Access and per-app System & App Protection Override, an Ask Every Time option and an indicator when an app controls another app. These are beta-only and must not be represented as 27.2.1 behavior. **Sources:** [g27-24.device-control-beta](https://developer.apple.com/news/?id=oqng0zjk) · [g27-24.full-disk-access-warning](https://support.apple.com/en-us/149699) **Scope:** 27.3 beta 2 only; not stable 27.2.1

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
