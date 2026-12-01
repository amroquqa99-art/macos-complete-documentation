# `window.utility-windows` — Utility windows

**Scope / النطاق:** AppKit utility-window type / نوع نافذة الأدوات في AppKit.

| Aspect | العربية / English |
|---|---|
| Role | `utilityWindow` يشير إلى `NSPanel` أو نوع مشتق؛ النافذة مساعدة لا تمثل بالضرورة مستندًا. / A utility window denotes an auxiliary panel type. |
| Independent policies | نوع النافذة ليس بديلًا عن `isFloatingPanel` أو `becomesKeyOnlyIfNeeded` أو `worksWhenModal`. افحص كل خاصية وحدها. / Do not use the type flag as a substitute for those panel properties. |
| Edge | قارن مفتشًا بحقل قابل للتحرير ولوحة أوامر دون نص. لا تفترض اختفاءها عند تبديل التطبيق دون قياس خصائص fixture. / Compare text and non-text inspectors; app switches require a fixture with declared policies. |
| Translation | اعرض دور نافذة الأدوات في التطبيق المالك؛ اجعل تفضيل الارتفاع وطلب التركيز منفصلين ومشروطين بالمضيف. / Set the app-owned utility role independently of raising and activation. |
| Verification | `WIN-19`: سجّل النوع، وسياسة floating، ونافذة key قبل وبعد التفاعل. / Record type, floating policy and key identity as separate observations. |

**Evidence / الدليل:** `windows.utility-panel-type`, `windows.panel-key-policy`; visual and device variants are unmeasured / الفروق البصرية والعتادية غير مقاسة.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-radius`: macOS 27 gives every window the same tighter corner radius. Apple does not publish a numeric radius here; keep point/pixel radius null until native captures are measured.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
