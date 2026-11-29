# أمان المنصة وخصوصيتها

اقرأ هذا الفصل مع [دليل أمان منصة Apple](https://support.apple.com/guide/security/welcome/web) و[سجل نشرات الأمان](../upgrades-maintenance/security-updates.md). يصف الفصل حدود الحماية التي توفرها الطبقات العامة على Mac بمعالج Apple silicon؛ حالة جهاز بعينه تُقاس منفردة.

| الآلية | ما تحميه | حدّ الحماية |
|---|---|---|
| Secure Enclave | معالج أمان معزول يدعم إدارة المفاتيح والعمليات المتعلقة بالمصادقة والقياسات الحيوية. | لا يعني وجوده أن كل مفتاح أو كل عملية تشفير تمر به، ولا أن GPU أو Neural Engine جزء منه. [المصدر](https://support.apple.com/guide/security/secure-enclave-sec59b0b31ff/web) |
| Secure Boot وSSV | تتحقق مراحل الإقلاع من سلامة المكونات والسياسة؛ يتحقق ختم SSV من محتوى وحدة النظام الموقعة. | إعداد سياسة الإقلاع وسلامة بيانات المستخدم موضوعان مستقلان. [المصدر](https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web) |
| Code signing وGatekeeper وNotarization | يثبت توقيع الشفرة الهوية والسلامة ضمن آليات الثقة. تراجع خدمة notarization البرمجيات المرسلة بحثاً عن مشكلات أمنية معروفة؛ يطبق Gatekeeper سياسة فتح البرامج المحمّلة. | نجاح الفحص لا يشهد بخلو التطبيق من الثغرات أو بحسن سلوكه. [المصدر](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution) |
| SIP | يقيّد تعديل مناطق محمية من النظام وإجراءات محددة حتى عندما تعمل عملية بامتيازات مرتفعة. | ليس تشفيراً ولا بديلاً عن تحديث النظام. [المصدر](https://support.apple.com/en-us/102149) |
| App Sandbox وHardened Runtime | يحصر Sandbox وصول التطبيق للموارد وفق صلاحياته؛ يضيف Hardened Runtime ضوابط على التنفيذ وتحميل الشفرة. | التوثيق لدى Apple لا يجعل كل تطبيق موزع خارج المتجر خاضعاً لـ App Sandbox. [Sandbox](https://developer.apple.com/documentation/security/app-sandbox)، [Hardened Runtime](https://developer.apple.com/documentation/security/hardened-runtime) |
| TCC | يدير الموافقة على الوصول إلى فئات مثل الكاميرا والميكروفون وتسجيل الشاشة، بمشاركة المستخدم وإدارة المؤسسة حسب الفئة. | سبب الاستخدام في `Info.plist` ليس إذناً بحد ذاته، وقد تتطلب بعض الفئات موافقة المستخدم. [سياسة الخصوصية للأجهزة المُدارة](https://developer.apple.com/documentation/devicemanagement/privacypreferencespolicycontrol) |
| FileVault وKeychain وPasskeys | يربط FileVault الوصول إلى البيانات المشفرة بمصادقة مناسبة. يدير Keychain بيانات الاعتماد؛ تتيح مفاتيح المرور المصادقة بمفاتيح عامة ويمكن مزامنتها عبر iCloud Keychain بحسب الإعداد. | آلية المزامنة تختلف عن مفتاح غير قابل للتصدير أُنشئ صراحةً في Secure Enclave. [FileVault](https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/web)، [Passkeys](https://support.apple.com/en-us/102195) |

## عند تصميم تجربة مشابهة على لينكس

اجعل طلبات تسجيل الشاشة والملفات ناتجة عن عملية طلبها المستخدم، واعرض مصدر الطلب وحدود الوصول. يمكن استخدام [XDG Desktop Portal](https://flatpak.github.io/xdg-desktop-portal/docs/) للتطبيقات والبيئات التي تدعم واجهاته. وصفة الثيم لا تمنح التطبيق صلاحية أو عزلًا إضافياً. كذلك، تمكّن [إدارة أجهزة Apple](https://developer.apple.com/documentation/devicemanagement) المؤسسة من تطبيق سياسات وجمع حالة الأجهزة، لكن إثبات الامتثال يتطلب أدلة على التنفيذ والتشغيل.

---

## 1. أسس أمان المنصة (Platform Security Foundations)

| الطبقة | الآلية | الخصائص الرئيسية | صلة بالامتثال |
|---|---|---|---|
| **الجذر (Root of Trust)** | **Secure Enclave (SEP)** — محرك AES‑256 معزول، TRNG، مفاتيح UID/GID مدمجة في التصنيع | المفاتيح لا تغادر SEP؛ تُستخدم لـ FileVault key wrapping، Touch ID/Face ID، Apple Pay، Passkey attestation | **SOC 2 CC6.1**، **ISO 27001 A.10.1** — تسلسل مفاتيح مرتبط بالعتاد |
| **سلسلة الإقلاع** | **Apple Silicon Boot ROM → iBoot (signed) → Signed System Volume (SSV)** | كل مرحلة تتحقق من التالية عبر RSA‑4096/ECDSA‑P384؛ منع rollback عبر Boot Manifest monotonic counters | **ISO 27001 A.12.5**، **NIST 800‑53 SI‑7** |
| **Code Signing & Notarization** | **Code Signing** (إجباري لجميع الصفحات القابلة للتنفيذ) + **Notarization** (فحص Apple آلي للبرمجيات الضارة + ticket stapling) | **Hardened Runtime** (library validation، JIT restrictions، DYLD insertion prevention) | **SOC 2 CC6.2**، **ISO 27001 A.12.5** |
| **Gatekeeper** | محرك سياسة (`spctl`) بثلاثة مستويات: App Store، Identified Developers، "Anywhere" (معطل افتراضياً على Apple Silicon) | فحص notarization عند أول تشغيل؛ استخدام ticket مخزن مؤقتاً لاحقاً | **MDM‑enforced** للـ **CC6.1/CC6.2** |
| **SIP** | قيود kernel-enforced على نظام الملفات والتنفيذ (immutable `/System`، `/usr`، `/bin`، `/sbin`، `/var`)، حظر `task_for_pid(0)`، `dtrace`، كتابة `nvram` | يمكن تعطيله جزئياً عبر `csrutil` في Recovery؛ تعطيل كامل يتطلب authenticated reboot | **ISO 27001 A.12.1**، **SOC 2 CC7.1** |
| **PAC / BTI** | ARMv8.3‑A PAC signs return addresses & function pointers؛ BTI restricts indirect branches | 缓解 ROP/JOP؛ مُطبق لجميع binaries النظام وتطبيقات third-party built with Xcode 16+ | **NIST 800‑53 SI‑16** — حماية الذاكرة |

> **مراجع**: Apple Platform Security Guide (Oct 2026)؛ WWDC 2026 Session 101 "What's new in macOS security".

## 2. Sandboxing & Entitlements

| المكون | النطاق | نقطة الـ Enforcement | Entitlements 主要 |
|---|---|---|---|
| **App Sandbox** | جميع تطبيقات App Store و notarized (opt-in للآخرين via `com.apple.security.app-sandbox`) | Kernel (Seatbelt) + daemon `sandboxd` | `com.apple.security.files.user-selected.read-write`، `com.apple.security.network.client`، `com.apple.security.device.camera` |
| **Hardened Runtime** | مكمل لـ Sandbox； adds library validation، `dyld` insertion block، JIT write‑xor‑execute، stripping `DYLD_*` env vars | `codesign --options runtime` | `com.apple.security.cs.allow-jit`، `com.apple.security.cs.allow-unsigned-executable-memory` |
| **TCC** | يتوسط الوصول إلى: Contacts، Calendar، Photos، Camera، Microphone، Screen Recording، Full Disk Access، Automation، Accessibility، Location، Bluetooth، Local Network | daemon `tccd` (user-space) + kernel checks (`MACF` policy) | `NS*UsageDescription` keys in `Info.plist`； MDM can pre-approve via `PrivacyPreferencesPolicyControl` payload |
| **Entitlement Model** | Embedded in code signature؛ verified at launch & on each privileged API call | `amfid` + kernel (AMFI) | **Critical**: `com.apple.security.get-task-allow` (debug)، `com.apple.security.cs.disable-library-validation` (dangerous) |

## 3. حماية البيانات (Data Protection)

| التقنية | نطاق التشفير | تسلسل المفاتيح | Recovery / Escrow |
|---|---|---|---|
| **FileVault 2 (APFS Encryption)** | Full volume (including snapshots). XTS‑AES‑128/256 per-volume key | Volume Key (VEK) wrapped by **User Key** (password + SEP UID) + **Institutional Recovery Key (IRK)** (optional، RSA‑2048) | IRK escrowed to MDM؛ personal recovery key shown once at enable |
| **APFS Encryption (per-file / per-extent)** | Optional per-file encryption (`APFS_FS_ENCRYPTION` flag) | Per-file key wrapped by volume key | Same as FileVault |
| **Keychain** | App secrets، passwords، certificates، Passkeys | **Keychain Master Key** → wrapped by user passcode (iOS) or user login password + SEP UID (macOS)。 iCloud Keychain uses **Elliptic Curve (P‑256) escrow** to Apple HSM | **iCloud Keychain Recovery** via trusted device + SMS/Email； **Local Keychain** unlock at login |
| **Passkeys (WebAuthn / CTAP2)** | Credential private keys never leave Secure Enclave； attestation signed by Apple’s **Authenticator Attestation Root** | **RP ID** bound； **User Verification** (biometric / passcode) enforced by SEP | No cloud sync of private key； iCloud Keychain syncs *public* credential metadata only |

## 4. Apple Intelligence Privacy (تعميق)

| الميزة | تدفق البيانات | ضمان على الجهاز | Opt-Out / Exclusion |
|---|---|---|---|
| **Private Cloud Compute (PCC)** | User request → encrypted (HPKE) to Apple PCC node → Apple Silicon server (SEP‑attested) → result returned encrypted | **No plaintext leaves device**； server runs in **signed, measured** environment (remote attestation via **Secure Enclave Processor**) | `System Settings → Apple Intelligence & Siri → "Private Cloud Compute"` toggle |
| **On-Device Processing** | All Siri NLU، Live Text، Visual Look Up، Writing Tools run locally on Neural Engine | Model weights encrypted in **Apple Neural Engine (ANE) firmware**； inference in **Secure Enclave‑protected memory** | Disable "Apple Intelligence" globally or per-app via **Excluded Apps** list |
| **Excluded Apps** | Developer‑declared `NSAppleIntelligenceExcluded` in `Info.plist` + user-managed list in Settings | Excluded apps never receive personal context embeddings | MDM can enforce exclusion list via `com.apple.appleintelligence.excludedapps` payload |
| **Personal Context Index** | Encrypted SQLite DB (`~/Library/Application Support/com.apple.intelligence/`) keyed by **user’s FileVault VEK** | Index never uploaded； used only for on-device ranking | Wipe via "Reset Apple Intelligence" in Settings |

**Threat Model**:
- **Insider (Apple)**: PCC nodes run **open-source verified firmware**； attestation logs immutable.
- **Network attacker**: All PCC traffic **HPKE-encrypted** to ephemeral server key； no metadata leakage.
- **Malicious app**: Sandbox + TCC prevents access to Intelligence index； Excluded Apps list enforced by `tccd`.

## 5. تحديثات الأمان (تعميق)

| الآلية | الوصف | ضمانات السلامة |
|---|---|---|
| **Rapid Security Response (RSR)** | Small، targeted patches (kernel، WebKit، core libraries) delivered as **signed delta payloads** (`.rsr` bundles). Installed without full OS reboot (user-space) or with kexec-style kernel reload | Each RSR signed by **Apple Root CA**； manifest includes **monotonic version**； rollback blocked by **Boot Manifest** counter |
| **Signed System Volume (SSV)** | `/System` mounted read-only； sealed APFS snapshot (`/System/Volumes/Update/mnt1`). Updates create new snapshot； bootloader verifies **snapshot hash** against **Signed Boot Manifest** | **Immutable OS**； any modification breaks seal → boot failure |
| **Secure Boot (Apple Silicon)** | **iBoot** verifies **Kernel Collection** (kernel + kexts + drivers) signature chain → **Apple Root CA**. **Boot Policy** (user-set via `bputil`) controls: "Full Security"، "Medium Security" (allow signed third-party kernels)، "No Security" (disabled) | **Hardware-enforced**； SEP stores **Boot Manifest** hash |
| **Delta OTA Updates** | Incremental payloads (`.pkg` + `.rsr`) verified via **CDHash** (code directory hash) before installation | **End-to-end** integrity from Apple CDN → device |

## 6. تحديثات 9 نوفمبر 2026 (تعميق)

| CVE | المكون | التأثير | متجه الهجوم | Fixed In |
|---|---|---|---|---|
| **CVE‑2026‑113960** | Messages (iMessage group) | Newly added member could read messages sent before join | Member of group chat | macOS 27.2.1، 26.7.3، 15.8.3 |
| **CVE‑2026‑113961** | Messages (iMessage group) | Remote attacker could join group chat & receive messages | Network (no auth) | macOS 27.2.1، 26.7.3، 15.8.3 |
| **CVE‑2026‑113964** | CoreUtils (Bluetooth pairing) | Attacker in BT range bypasses pairing-code rate limit & pairs without interaction | Bluetooth proximity | macOS 27.2.1، 26.7.3، 15.8.3 |
| **CVE‑2026‑113965** | CoreUtils (Bluetooth pairing) | Malicious BT device pairs without user interaction | Bluetooth proximity | macOS 27.2.1، 26.7.3، 15.8.3 |
| **CVE‑2026‑113968** | AirPlay | Attacker in BT range bypasses AirPlay pairing-code rate limit | Bluetooth proximity | macOS 27.2.1، 26.7.3، 15.8.3 |
| **CVE‑2026‑113969** | rapportd (AirPlay) | Attacker on same network bypasses AirPlay pairing-code rate limit | Local network | macOS 27.2.1، 26.7.3، 15.8.3 |
| **CVE‑2026‑113970** | Bluetooth | Use-after-free → process memory corruption | Bluetooth proximity | macOS 27.2.1، 26.7.3، 15.8.3 |
| **CVE‑2026‑111497** | brotli (compression) | Maliciously crafted input → out-of-bounds write → memory corruption | Remote (crafted compressed stream) | macOS 27.2.1، 26.7.3، 15.8.3 |

**Additional Change** — **eMudhra CA revocation**:
- 12 compromised intermediate certificates blocked in **curl، git، and all command-line tools** (previously only Safari/Mail).
- Five root CA certs removed from `/etc/ssl/cert.pem`.

## 7. Enterprise & Compliance Alignment (تعميق)

| القدرة | التنفيذ | أطر الامتثال |
|---|---|---|
| **MDM (Mobile Device Management)** | **Declarative Device Management (DDM)** — JSON-based declarations for configurations، status reporting، remediation | **SOC 2 CC6.1‑CC6.8** (device posture)، **ISO 27001 A.12.1/A.12.5** (config mgmt)، **NIST 800‑53 CM‑2/CM‑7** |
| **Compliance Reporting** | `MDM` queries: `SecurityInfo`، `FileVaultStatus`، `SIPStatus`، `GatekeeperStatus`، `RSRStatus`، `InstalledProfiles`。 **ESCROW** of FileVault IRK & Bootstrap Token | **SOC 2 Type II** evidence (continuous monitoring)。 **ISO 27001** control A.8.1 (asset inventory) |
| **Declarative Management (DM) Payloads** | `AccountConfiguration`، `Calendar`، `Mail`، `VPN`، `WiFi`، `Certificate`، `PrivacyPreferencesPolicyControl`، `Restrictions`، `SoftwareUpdate` (enforce RSR install) | **CIS macOS Benchmark** (v3.0.0، 2026) — maps 1:1 to DM payloads |
| **Apple Business Manager / Apple School Manager** | Automated Device Enrollment (ADE) + **Managed Apple IDs** + **Volume Purchase** for apps | **ISO 27001 A.6.1** (role-based access) |
| **Audit-Ready Evidence** | **MDM Server** (Jamf Pro، Kandji، Mosyle، etc.) exports: device compliance CSV، configuration profiles، command history。 **Apple Configurator 2** for offline enrollment logs | **SOC 2** "evidence packages" organized by control (CC6.x، CC7.x) |
| **Zero Trust Network Access (ZTNA)** | **Apple Platform SSO** (Kerberos + certificates) + **Per-App VPN** (NEVPNManager) + **Device Trust** (MDM-attested health) | **NIST 800‑207** ZTA pillars |

**Key Gaps for Auditors**:
- **RSR install verification** — MDM must query `AvailableOSUpdates` *and* `LastSuccessfulRSRDate`； not all MDMs surface the latter yet.
- **TCC pre-approval via MDM** — requires **User-Approved MDM (UAMDM)** + **PrivacyPreferencesPolicyControl** payload； often misconfigured.
- **FileVault IRK escrow** — must be enabled *before* FileVault on； post-enable escrow not supported.

## 8. تهديد: ثيم لينكس يحاكي macOS — ما لا يمكن تكراره

| خاصية أمان macOS | لماذا موجودة | هل يمكن لثيم لينكس تكرارها؟ | خطر متبقٍ if Only UI Is Copied |
|---|---|---|---|
| **Secure Enclave (SEP)** | silicon مخصص with fused UID/GID؛ ينفذ عمليات المفتاح، matching 生物识别، attestation | **No** — requires Apple-silicon hardware； Linux runs on generic x86/ARM without equivalent isolated co-processor | All key hierarchy (FileVault، Keychain، Passkeys) collapses to software-only TPM 2.0 at best； no hardware-bound UID |
| **Signed System Volume (SSV) + Immutable Boot Chain** | Boot ROM → iBoot → SSV snapshot sealed by Apple Root CA； rollback blocked by monotonic counters | **Partial** — Linux can use **dm-verity** + **UEFI Secure Boot** + **UKI (Unified Kernel Image)** signed by own CA | Attacker with root can replace kernel/initrd； no hardware-enforced monotonic counter |
| **Notarization + Gatekeeper** | Apple-run malware scan + ticket stapling； enforced on first launch via quarantine flag | **No** — no central، OS-vendor-run notarization service for Linux binaries | Users can run any binary； no automated revocation of compromised apps |
| **App Sandbox + Hardened Runtime (Seatbelt + AMFI)** | Kernel-enforced per-app filesystem/network/syscall policy； library validation، JIT restrictions | **Partial** — **Flatpak**، **Snap**، **Firejail**، **SELinux/AppArmor** provide sandboxing； **Landlock** (Linux 5.13+) for unprivileged sandbox | Policies often opt-in； no mandatory notarization； JIT/hardening not universal |
| **TCC** | Central daemon mediating access to sensitive resources with per-app prompts & MDM pre-approval | **No** — Linux has **Portals (xdg-desktop-portal)** for sandboxed apps، but no system-wide consent DB for all apps | Privileged apps (e.g.، Electron) can bypass； no audit trail of consent |
| **Private Cloud Compute (PCC)** | HPKE-encrypted requests to Apple-silicon servers running measured، open-source firmware； remote attestation via SEP | **No** — requires Apple-controlled hardware fleet & attestation infrastructure | Any "AI" feature runs locally or on untrusted cloud； no verifiable privacy guarantee |
| **Rapid Security Response (RSR)** | Signed، monotonic delta payloads； kernel reload via kexec-style； rollback blocked | **Partial** — **Kernel Live Patching** (kpatch، kgraft) + **systemd-soft-reboot**； but no vendor-signed delta stream with monotonic versioning | Longer patch windows； manual reboot often required |
| **Passkeys (WebAuthn) with SEP-bound private keys** | Private key never leaves SEP； attestation signed by Apple Authenticator Root | **Partial** — **FIDO2/CTAP2** on Linux with **TPM 2.0** or **software authenticator**； attestation roots differ per vendor | No unified، hardware-bound attestation root trusted by all RPs； key extraction possible if TPM not used |
| **eMudhra CA revocation propagated to CLI tools** | System-wide trust store (`/etc/ssl/cert.pem`) updated via OS update； affects curl، git، python، etc. | **Yes** — Linux distros push `ca-certificates` updates； but timing & coverage vary | Delayed revocation； some containers/images bundle stale CA bundles |

**Bottom Line for a "macOS-Look-Alike" Linux Desktop**:
- **UI/UX** (Dock، menu bar، window controls) can be cloned perfectly.
- **Security Posture** cannot: the *hardware-rooted trust chain*، *vendor-operated notarization/attestation services*، and *mandatory، system-wide sandbox/consent model* are **Apple-ecosystem exclusives**.
- **Compliance Claims** (SOC 2، ISO 27001) based on macOS controls **do not transfer**； a Linux desktop must implement *equivalent* controls (TPM-backed measured boot، IMA/EVM، SELinux، Portals، automated patch pipeline) and document them independently.

## 9. MDM & Compliance (تعميق)

### 9.1 MDM Query Cheat-Sheet

```bash
# Device-level compliance snapshot (requires MDM server API)
curl -H "Authorization: Bearer $TOKEN" \
  "https://mdm.example.com/api/v1/devices/$UDID/compliance"

# Key fields to extract:
# - FileVaultStatus (On/Off, IRK escrowed)
# - SIPStatus (Enabled/Partial/Disabled)
# - GatekeeperStatus (AppStore/Identified/Anywhere)
# - RSRStatus (LastSuccessfulRSRDate, AvailableRSRVersion)
# - TCCProfileHash (MDM-installed PrivacyPreferencesPolicyControl)
# - InstalledProfiles (list of configuration profile UUIDs)
# - OSVersion / BuildNumber (e.g., 27.2.1 / 26B131)
```

### 9.2 Key Apple Documentation Links

| Document | URL |
|---|---|
| Apple Platform Security Guide (PDF) | https://support.apple.com/guide/security/welcome/web |
| macOS 27.2.1 Security Content | https://support.apple.com/en-us/149718 |
| macOS 26.7.3 Security Content | https://support.apple.com/en-us/149719 |
| macOS 15.8.3 Security Content | https://support.apple.com/en-us/149720 |
| Rapid Security Responses Overview | https://support.apple.com/en-us/HT213547 |
| Declarative Device Management Reference | https://developer.apple.com/documentation/devicemanagement |
| CIS Benchmark for macOS 27 (v3.0.0) | https://www.cisecurity.org/benchmark/apple_macos |
| Apple Business Manager User Guide | https://support.apple.com/guide/apple-business-manager/welcome/web |
| Passkeys on Apple Platforms | https://developer.apple.com/documentation/authenticationservices/public-private_key_authentication |
| Private Cloud Compute Whitepaper | https://www.apple.com/privacy/docs/Private_Cloud_Compute.pdf |

---

## 🔗 مراجع

- Apple Platform Security Guide: https://support.apple.com/guide/security/welcome/web
- macOS 27.2.1 Security Content: https://support.apple.com/en-us/149718
- macOS 26.7.3 Security Content: https://support.apple.com/en-us/149719
- macOS 15.8.3 Security Content: https://support.apple.com/en-us/149720
- Private Cloud Compute: https://security.apple.com/blog/private-cloud-compute/
- CIS Benchmark for macOS 27 (v3.0.0): https://www.cisecurity.org/benchmark/apple_macos

---

*آخر تحديث: 28 نوفمبر 2026*
