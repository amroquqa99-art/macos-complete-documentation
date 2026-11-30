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

[Wayland `xdg-shell` protocol](https://github.com/wayland-mirror/wayland-protocols/blob/main/stable/xdg-shell/xdg-shell.xml) defines these own-surface requests. GNOME Shell/Mutter and KDE Plasma/KWin are candidate hosts; no compatibility run occurred. / البروتوكول مرجع حدود الصلاحية؛ تكامل GNOME/KDE لم يُختبر.
