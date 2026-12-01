# `window.active-and-inactive-windows` — Active and inactive windows

**Scope / النطاق:** AppKit identities and the active app menu / هويات AppKit وقائمة التطبيق النشط.

| Aspect | العربية / English |
|---|---|
| State | `NSApplication.isActive` يصف التطبيق؛ `NSWindow.isMainWindow` يصف نافذته الرئيسية. سجّل `isKeyWindow` لحالة الإدخال بصورة منفصلة. / Track app activation, main-window identity and key-window identity separately. |
| Observable output | شريط القوائم يُظهر اسم وقوائم التطبيق النشط؛ إطار أعلى ليس دليلاً كافيًا على تغير كل الحالات. / The menu bar follows the active app; a front frame is not proof that all identities changed. |
| Edge | قارن تطبيقًا بلا نوافذ، ونافذة خلفية، ولوحة تستقبل الإدخال. لم تُرصد دلالات النقر الأول أو المظهر الباهت على `26B131`. / Test no-window apps, background windows and keyboard panels without assuming first-click or inactive appearance rules. |
| Translation | لا تربط سياسة تنشيط التطبيق بحدث ترتيب واحد؛ اعرض الحالة التي يؤكدها المضيف. / Consume confirmed activation separately from stacking changes. |
| Verification | `WIN-14`: في تطبيقين، قارن تغيير التطبيق مع `orderFront` داخل التطبيق الحالي. / Compare switching apps with ordering a window within the active app. |

**Evidence / الدليل:** `windows.app-and-window-identity`, `windows.focus-separation` (`VERIFIED_OFFICIAL`). Other focus/accessibility variants remain unobserved / النسخ الأخرى غير مرصودة.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.sidebar-edge-accent`: macOS 27 sidebars expand to window edges while refracting app content and wallpaper; sidebar icons regain the app accent color to clarify the key window, with per-item tint support in List and Label APIs.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
