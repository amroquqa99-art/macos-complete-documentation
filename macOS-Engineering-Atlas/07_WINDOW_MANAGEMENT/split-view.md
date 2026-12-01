# `window.split-view` — Split View

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | نافذتان مدعومتان في Space مشتركة جديدة؛ تاريخ الفروق غير مدروس. / Two supported windows sharing a new Space; historical changes pending. |
| 6–9: visuals | نافذتان جنبًا إلى جنب وفاصل بينهما؛ الهندسة الدنيا والطبقات غير مقاسة. / Side-by-side windows with a divider; minimum widths and layering unmeasured. |
| 10–14: states, transitions, I/O | `Full Screen > Left/Right of Screen` ثم اختر النافذة الثانية. اسحب الفاصل لتعديل التقسيم أو انقره مرتين لإرجاع الأحجام الأصلية. `Replace Tiled Window` لتبديل طرف؛ اختيار `Move Window to Desktop` يترك الطرف الآخر بملء الشاشة في Space خاصة به. / Pair, resize/reset, replace, or detach one side while retaining the other full screen. |
| 15–16: motion, sound | منحنى ظهور النافذة الثانية واستجابة الفاصل وتأخير التسوية والصوت `UNKNOWN`. / Pairing/divider dynamics and audio unmeasured. |
| 17–19: dependencies, relations, APIs | `window.full-screen`, `shell.spaces`, `shell.mission-control`, `shell.dock`. الواجهة العامة هنا دليل المستخدم. / Full Screen, Spaces and Mission Control participate; this record does not specify a pairing API. |
| 20–23: edges, preferences, AX, variants | على شاشة أخرى يلزم `Displays have separate Spaces`. قِس رفض التطبيق، حدود الحد الأدنى، إلغاء اختيار البديل، وفصل شاشة، واختبر الفاصل دون مؤشر. / Separate Spaces is required on other displays; test incompatible windows, cancellation, output loss and keyboard access. |
| 24–25: implementation | نمذج الزوج وهوية كل نافذة ودور كل جهة. تَحقق من الطرفين قبل إنشاء workspace، وانتظر تأكيد نتيجة الفك. / Track pair and window IDs separately; validate both candidates and confirm detach outcomes. |
| 26–29: evidence, tests, acceptance, sources | `windows.split-setup`, `windows.split-detach`، [نموذج الفك](../24_STATE_MACHINES/split-view.json)، [اختبار عملي](../25_TEST_SCENARIOS/window-management.md). / Check each side can detach with the other remaining full screen. |
| 30–32: confidence, unknowns, limits | النتائج من الدليل الرسمي؛ النموذج Endpoint abstraction `INFERRED`. هوية Space بعد الفك وتوقيت نقل التركيز غير مثبتين. / Endpoint model is inferred; Space identity and focus timing are unverified. |

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.sidebar-edge-accent`: macOS 27 sidebars expand to window edges while refracting app content and wallpaper; sidebar icons regain the app accent color to clarify the key window, with per-item tint support in List and Label APIs.
- `g27-19.sidebar-sizing-behavior`: macOS sidebars have small, medium and large sizes affecting row height, text and glyph size; users can change sidebar icon size in General settings. Sidebars may collapse as windows shrink; do not place critical actions at the bottom.
- `g27-19.sidebar-background-extension`: Sidebars can float in the Liquid Glass layer while visually rich content extends underneath. NSBackgroundExtensionView can extend content beyond safe areas under titlebar/sidebar/inspector and modifies edge content to fill the container.
- `g27-19.splitview-separator`: titlebarSeparatorStyle defaults to automatic and overrides NSSplitViewItem preferences when explicitly set. allowsFullHeightLayout defaults true and applies only to sidebar/inspector split-view items.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
