# `window.shadow` — Window shadow

**Scope / النطاق:** observable AppKit shadow toggle / مفتاح الظل في AppKit.

| Aspect | العربية / English |
|---|---|
| State | `NSWindow.hasShadow` يحدد وجود الظل؛ تغييره يبطل الظل ويجبر إعادة حسابه. / Changing the flag invalidates and recomputes the shadow. |
| Measurement | ثبّت الخلفية والمقياس والإطار، ثم قارن أشرطة عينات عند الحواف والزوايا بقيمة المفتاح المعاكسة. / Lock backdrop, scale and frame; compare edge and corner samples against the opposite flag. |
| Edge | اختبر التركيز وReduced Transparency كلًا بعينة مستقلة. لا تُستنتج قيمة blur أو opacity من لقطة دعائية. / Separate focus and transparency variants; promotional images cannot establish shader parameters. |
| Translation | اجعل قرار الظل وإعادة الرسم مستقلين عن قرار مستوى النافذة واختار مالك الظل حسب compositor أو العميل. / Keep shadow rendering separate from stacking policy. |
| Verification | `WIN-16`: غيّر قيمة المفتاح دون تحريك الإطار وسجّل الفرق المرئي. / Toggle while leaving the frame unchanged and capture the visual delta. |

**Evidence / الدليل:** `windows.shadow-toggle`; kernel, extent and timing are `UNKNOWN` / معاملات الظل ومدته مجهولة.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-radius`: macOS 27 gives every window the same tighter corner radius. Apple does not publish a numeric radius here; keep point/pixel radius null until native captures are measured.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
