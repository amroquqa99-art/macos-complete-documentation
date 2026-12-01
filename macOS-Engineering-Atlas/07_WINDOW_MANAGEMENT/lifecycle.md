# `window.lifecycle` — Window lifecycle

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | إدارة إنشاء النافذة وإغلاقها ضمن دورة حياة التطبيق. تاريخ الفروق مؤجل. / Window creation and closure within the app lifecycle; history pending. |
| 6–9: visuals | تمييز الإطار المرئي عن النافذة المصغرة في Dock. قياسات الزر والحاوية والطبقات غير متاحة. / Distinguish window frame and minimized Dock representation. Control geometry and layers are unmeasured. |
| 10–14: states, transitions, I/O | النموذج الوصفي: `open → close requested → closed` أو `open` عند الرفض. `Command-W` طلب إغلاق؛ `Command-M` تصغير، و`Command-Q` طلب إنهاء التطبيق (`windows.commands`, `windows.close-veto`). / Closing can be declined; minimize and quit are distinct commands. |
| 15–16: motion, sound | مدد الحركة `UNKNOWN`. `performClose` يبرز زر الإغلاق لحظيًا؛ Apple توثّق صوت التنبيه عندما لا يمكنه الإغلاق. / `performClose` briefly highlights the control and can emit an alert when it cannot close. |
| 17–19: dependencies, relations, APIs | `NSWindow.performClose`, `NSWindowDelegate.windowShouldClose`, `NSApplicationDelegate.applicationShouldTerminateAfterLastWindowClosed`; يرتبط بـ `edge.close-vs-quit` و`window.restoration`. / Window and application delegates own distinct decisions. |
| 20–23: edges, preferences, AX, variants | اختبر مستندًا غير محفوظ عند الإغلاق، و`NSPanel` باقية عند إغلاق آخر نافذة، وتحقق من إجراءات VoiceOver. أثر استعادة النوافذ عند الإنهاء يتبع الإعداد ودعم التطبيق. / Test uncommitted edits, an outstanding panel, VoiceOver actions and app-supported restoration. |
| 24–25: implementation | تتبع معرّف النافذة ومعرّف التطبيق مستقلين. لا تحذف النافذة عند إرسال الطلب؛ انتظر تأكيدًا أو إزالة من المضيف. / Track window and app IDs independently; wait for successful close rather than assuming a close request destroys a window. |
| 26–29: evidence, tests, acceptance, sources | `windows.commands`, `windows.close-veto`, `windows.last-close-policy`. fixture AppKit بسياسة رفض ثم قبول؛ تحقّق من ثبات معرّف النافذة بعد الرفض وزوالها بعد التأكيد. / Use a fixture app that denies and then accepts close; assert the window survives denial. |
| 30–32: confidence, unknowns, limits | API ودليل مستخدم موثقان؛ توقيت `26B131` وترتيب التركيز بعد الإغلاق لم يُقاسا. / Documented API and guide; build-specific timings and post-close focus are unmeasured. |

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-titlebar-api`: AppKit exposes standard close/minimize/zoom/full-screen buttons, title visibility, titlebar accessories and window frame coordinates. The frame includes the titlebar; standardWindowButton may return nil for unsupported button types.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
