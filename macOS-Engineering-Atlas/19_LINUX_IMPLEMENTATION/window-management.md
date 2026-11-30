# ترجمة إدارة النوافذ إلى Linux / Linux window-management translation

`INFERRED`: خريطة تنفيذ مستقلة تُختبر لكل Shell وCompositor وإصدار. / Independent proposals; validate against the selected shell, compositor and version.

| Feature | Candidate class / التصنيف المقترح | Contract / حدود العقد |
|---|---|---|
| Close / lifecycle | `direct` for owned window; `shell` for foreign windows | `xdg_toplevel.close` is a compositor-to-client request, not a termination guarantee; distinguish request from destruction. / افصل طلب الإغلاق عن زوال النافذة وخروج التطبيق. |
| Minimize | `direct` for own request; `shell` or `compositor` for integrated Dock | `xdg_toplevel.set_minimized` requests minimization; do not build restore/foreign-window inventory on this interface alone. / التصغير طلب؛ اعتمد تكامل المضيف للرصد والاستعادة. |
| Fill and Zoom | `direct` for client maximize request; `shell` for global Fill; `framework` for standard-frame convention | Maximize can approximate Fill. Zoom needs an app-specific standard frame and reversible user frame; an ordinary Wayland client cannot assign arbitrary positions to foreign windows. / لا تساوِ maximize مع Zoom؛ الإطار القياسي يحتاج اتفاقًا مع التطبيق. |
| Tiling and Full Screen | `compositor` or `shell`; `direct` for owned fullscreen request | The compositor owns layout and clipping. `xdg_toplevel.set_fullscreen` alone says nothing about a dedicated workspace or bar policies. / لا تفترض أن fullscreen ينشئ مساحة مستقلة. |
| Split View and Spaces | `shell` / `compositor` | Pair windows and maintain output-local workspace membership in the compositor or shell. Detach one member without closing the other. / نمذج العضوية والفصل مع معرفين مستقلين. |
| Stage Manager | `extension` or `shell` with supported host hooks | Store group membership separately from workspace assignment; only enable controls supported by the host. / افصل المجموعة عن Workspace وقيّد التحكم بقدرات المضيف. |
| Focus and Z-order | `shell` / `compositor` for global policy | Do not treat client activation requests as guarantees of focus or stacking; record confirmed host outcomes. / لا تخلط طلب التركيز بتأكيده أو بترتيب الطبقات. |
| Sheets and app-modal windows | `direct` in the owned application, with toolkit support | Parent relationship, event suppression and completion semantics are separate; setting an `xdg_toplevel` parent alone is not a document-modal queue. / افصل المؤالفة مع الأب عن الحجب وطابور الحوارات. |
| Popovers and floating panels | `direct` for toolkit-owned surfaces; `shell` or `compositor` for global levels | `xdg_popup` supports anchored positioning. Toolkit dismissal or AppKit-style panel-key policy must be assessed separately. / الموضع المرتبط لا يضمن تطابق الإغلاق أو سياسة تركيز اللوحات. |
| Child stacking and activation | `direct` for toolkit-owned state; `compositor` for global policy | A declared parent is not a promise of AppKit's one-way frame movement and relative ordering. Track confirmed activation separately. / العلاقة وحدها لا تضمن ترتيب AppKit أو تزامن الحركة. |
| Title controls, toolbar, utility and tabs | `standalone` or `direct` within the owning toolkit | Persist logical document/action IDs; button and tab operations depend on app capabilities and decoration ownership. / افصل هويات المستندات والإجراءات عن العرض ومصدر الزخارف. |
| Drag, resize and shadows | `compositor` plus toolkit support | Surface gestures and size limits must follow the selected protocol. Assign one owner for the shadow and do not measure it as window bounds. / حدّد مالك الظل وافصل الصورة عن مساحة الإطار. |
| Display topology, restoration, Mission Control | `shell` / `compositor`; app-owned document restoration | Refresh layout on topology change; don't imply document restoration from compositor geometry. Scope overview by output only where the host supports that policy. / حدّث المخطط عند تغيّر الشاشات وافصل استعادة التطبيق عن هندسة سطح المكتب. |

[Wayland `xdg-shell` protocol](https://github.com/wayland-mirror/wayland-protocols/blob/main/stable/xdg-shell/xdg-shell.xml) defines these own-surface requests. GNOME Shell/Mutter and KDE Plasma/KWin are candidate hosts; no compatibility run occurred. / البروتوكول مرجع حدود الصلاحية؛ تكامل GNOME/KDE لم يُختبر.

## Display disconnect

**`INFERRED` — `compositor` for placement, `direct` for app state.** على Wayland، يمكن للتطبيق الاحتفاظ بهوية المستند وإعادة رسم سطحه حسب التهيئة التي يتلقاها. `xdg_surface.set_window_geometry` يصف حدود السطح محليًا؛ لا يوفّر تعيين موضع نافذة عليا عالميًا. تظل إعادة توزيع النوافذ مسؤولية compositor. / On Wayland, the app owns document continuity and surface rendering. `xdg_surface.set_window_geometry` describes surface-local bounds; top-level window relocation belongs to the compositor.

قارن جلسة GNOME/Mutter وجلسة KDE/KWin بعد تسجيل إصداريهما، باستخدام شاشتين ممتدتين وبنفس تسلسل [`WIN-20`](../25_TEST_SCENARIOS/window-management.md). إذا لم يعرض مسار الرصد إحداثيات عالمية، سجّل عدم إتاحتها واستعمل اختبار الوصول للنافذة، دون تعويض الإحداثيات بقيمة مفترضة. لم تُجرَ مقارنة على أي مضيف. / Run the `WIN-20` sequence separately on versioned GNOME/Mutter and KDE/KWin sessions. If the observation path lacks global coordinates, record them as unavailable and check window reachability instead. No host comparison has been run.

## L06 — Resize adapter

Candidate independent adapter: keep frame and content size policies distinct, reject ambiguous combinations in the model, and let the compositor/toolkit own negotiated geometry. Model user-resize and programmatic resize separately. Do not infer a foreign window's content rectangle from its outer frame. For a client-owned window, record requested, proposed, accepted and actually configured size; for foreign windows, use the available host authority rather than pretending the application can control every frame. Explicitly separate the live gesture transaction from each resize update. See [resize policy](../07_WINDOW_MANAGEMENT/resize.md) and [unexecuted reference fixtures](../25_TEST_SCENARIOS/window-management.md#l06--resize-policy-fixtures). No platform fidelity test has run.
