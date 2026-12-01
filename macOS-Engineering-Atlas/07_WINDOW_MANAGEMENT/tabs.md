# `window.tabs` — Tabbed windows

**Scope / النطاق:** application window tabs in the macOS guide, not web tabs / تبويبات نوافذ التطبيقات لا تبويبات الويب.

| Aspect | العربية / English |
|---|---|
| States | نافذة تحمل تبويبات مرتّبة ومختارة؛ Tab Overview يعرض مصغراتها في التطبيقات الداعمة. / Supporting apps expose ordered tabs, selection and an overview. |
| Transitions | اسحب لإعادة الترتيب، أو استخدم `Move Tab to New Window` لفصل التبويب. `Merge All Windows` يدمج النوع الحالي فقط إذا كان التطبيق يعرض أنواع نوافذ مختلفة. / Reorder or detach tabs; merge is scoped to the current type in mixed-type apps. |
| Options | `Prefer tabs when opening documents` يغيّر طريقة فتح المستندات؛ `Control-Tab` و`Control-Shift-Tab` يتنقلان بين التبويبات حيث يدعم التطبيق ذلك. / Preference and keyboard behavior depend on app support. |
| Edge | افحص الحفظ وتحديد التبويب بعد الفصل، ولا تفترض دعم أوامر Tab في كل نافذة. / Verify document state and selection after detach; not every window supports tabs. |
| Translation | احتفظ بهوية المستند منفصلة عن النافذة المضيفة؛ أعد الإسناد بدل إعادة فتحه كملف جديد. / Reparent the document view without assuming a reopen. |
| Verification | `WIN-18`: ادمج نوافذ من نوعين، ثم افصل تبويبًا وراجع المستندات وهوياتها. / Use a mixed-type fixture and verify membership and document continuity. |

**Evidence / الدليل:** `windows.tab-operations`, `app.feature.tabs-policy`, `apple.windows.tabs`. Focus restoration and animation are unmeasured / استعادة التركيز والحركة غير مقاستين.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.toolbar-item-groups`: NSToolbarItemGroup subitems are attached and dragged as a single item; the system adapts presentation to available space/settings, and a subitem action takes precedence over the group action.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
