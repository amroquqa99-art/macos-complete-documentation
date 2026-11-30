# ترجمة أصوات النظام / System sound translation

`INFERRED` — أوصاف مرشحة لا تعني التطابق. / Candidate mappings, not fidelity results.

| Capability | Candidate | Verification / التحقق |
|---|---|---|
| Boot cue | `service` or hardware-dependent; keep separate from desktop login cue | Check cold start vs reboot, enable/disable policy and ownership. / افصل الإقلاع عن جلسة الدخول. |
| Alerts, volume feedback, Trash | `shell` or application-owned `direct`, with redistributable sounds | Compare enable/disable, routing, muted output and a visible alternative. / افحص الإيقاف والكتم والبديل المرئي. |
| Notification audio | `shell` plus notification policy | Check notification stays visible when its sound alone is disabled. / افصل الظهور عن الصوت. |
| Audio routing and accessibility | `service` candidate: PipeWire and session policy; assistive speech remains separate | Verify device loss and restart, mono/stereo, and whether speech and media can be controlled independently. / افحص فصل المخرجات والنطق والوسائط. |
