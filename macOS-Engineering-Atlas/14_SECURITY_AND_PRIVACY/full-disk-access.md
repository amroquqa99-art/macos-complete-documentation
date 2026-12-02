# `security.full-disk-access` — Full Disk Access

## Purpose / الغرض

Full Disk Access is a high-impact privacy authorization for applications that need broad access to protected user data. It is not interchangeable with a user choosing one file in an Open dialog, a regular sandbox entitlement, or Screen & System Audio Recording.

## Stable 27.2.1 baseline / خط الأساس المستقر

Apple's current guidance warns that Full Disk Access can allow an app to read, modify, delete, or export data across the Mac, including Messages, email, photos/videos, and data belonging to other user accounts. Its legitimate uses include some backup and security workflows, but the breadth of access makes least-privilege review essential.

An ordinary app should request only the data and operations necessary for its stated feature. The visual state of a permission switch is not proof that a particular file operation succeeded; authorization, filesystem ACLs, sandbox entitlement and current process identity remain separate checks.

**AI-agent design rule:** do not request or assume Full Disk Access by default. Prefer explicit user-selected folders/files, per-operation consent, scoped access and an auditable data boundary. This is an implementation recommendation derived from the documented access breadth, not an Apple requirement for every agent.

## macOS 27.3 beta-only changes / تغييرات تجريبية فقط

Apple announced in macOS 27.3 beta 2:
- More granular Full Disk Access choices for specific protected folders.
- System & App Protection Override for selected apps that another app may control.
- An Ask Every Time permission option.
- A transparency indicator when one app controls another through System & App Protection Override.
- Existing previously granted permissions remain in effect during the beta transition.

These are **not part of stable 27.2.1 / 26B131**. The final 27.3 behavior, UI, entitlements, migration rules and exact beta build require a later verification round.

## State model / نموذج الحالة

`NOT_REQUESTED → REQUESTED → GRANTED | DENIED | CANCELLED`

For future granular scope, add a separate scope object rather than overloading `GRANTED`:
`GRANTED_ALL`, `GRANTED_SELECTED_FOLDERS`, `ASK_EVERY_TIME`, `REVOKED`, `STALE_IDENTITY`.

Never log file contents, message/email bodies, user names, recovery keys or actual paths from personal data. Fixtures use synthetic test folders and disposable accounts.

## Linux translation boundary

Flatpak portals and a user-selected document/folder workflow can provide narrower grants. A file picker grant is not Full Disk Access. A host administrator, Polkit rule, SELinux label or broad filesystem group must not be presented as equivalent user consent. The Linux adapter should store a per-application, per-resource capability receipt and deny by default.

## Reference fixture

Read the permission state on an authorized disposable Mac; inspect the explanatory text and app list; do not grant broad access, enumerate personal directories or run a backup. Test folder-specific scope only on a separate 27.3 beta snapshot after that release is independently confirmed.

**Acceptance:** OPEN. No native 26B131 capture or access test is available.

## G27-24 — Security and privacy evidence

- `g27-24.full-disk-access-risk`: Apple warns that Full Disk Access can expose messages, email, photos, video and data in other user accounts, including read/change/delete/export capability. Treat this as high-impact access, especially for autonomous agents; request the narrowest available folder scope. **Sources:** [g27-24.full-disk-access-warning](https://support.apple.com/en-us/149699) · [g27-24.device-control-beta](https://developer.apple.com/news/?id=oqng0zjk) **Scope:** 27.3 beta 2 only; not stable 27.2.1
- `g27-24.future-granular-access`: macOS 27.3 beta 2 proposes per-folder Full Disk Access and per-app System & App Protection Override, an Ask Every Time option and an indicator when an app controls another app. These are beta-only and must not be represented as 27.2.1 behavior. **Sources:** [g27-24.device-control-beta](https://developer.apple.com/news/?id=oqng0zjk) · [g27-24.full-disk-access-warning](https://support.apple.com/en-us/149699) **Scope:** 27.3 beta 2 only; not stable 27.2.1
- `g27-24.future-preserved-grants`: Apple says permissions already granted remain in effect when the new beta permission flow is introduced; migration tests must separate pre-existing grants from new consent flows. **Sources:** [g27-24.device-control-beta](https://developer.apple.com/news/?id=oqng0zjk) **Scope:** 27.3 beta 2 only; not stable 27.2.1

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
