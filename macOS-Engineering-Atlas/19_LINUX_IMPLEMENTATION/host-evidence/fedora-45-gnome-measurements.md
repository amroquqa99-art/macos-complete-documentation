# قياسات مضيف Linux مُسمّى / Named Linux host measurements

**الحالة / State:** `VERIFIED_EMPIRICAL` — بيانات ملاحَظة على مضيف فعلي واحد، قراءة فقط، بتاريخ 2026-11-30. لا تقيس هذه الوثيقة سلوك macOS؛ هي أساس مقارنة طبقة الترجمة. / Empirical, read-only observations from one real host on 2026-11-30. Nothing here measures macOS behavior.

| بند / Item | قيمة / Value |
|---|---|
| Host / المضيف | Fedora Linux 45 (Workstation Edition), kernel `7.3.6-300.fc45.x86_64`, `x86_64` |
| Session | Wayland (`XDG_SESSION_TYPE=wayland`, `WAYLAND_DISPLAY=wayland-0`)، GNOME Shell 51.1، Mutter 51.1، `xdg-desktop-portal` عامل ضمن الجلسة |
| Audio server | PipeWire 1.6.12 (server cookie 2420144547)، WirePlumber عامل، `pipewire-pulse` عامل |
| الدليل / Evidence | `host-capture.txt` (SHA-256 `7c5e81abdbbc3299353f994e406d7f31b5779776b759ae2de6848c551be294cf`)، `host-graph.txt` (SHA-256 `3a27b940dd8d6370ab9809604441302d212317d61955e389c32b4800aa66167a`) |

## ما ثبت فعليًا / What was established

1. **توزيع الطبقات موجود كما وصفته المصادر.** `wpctl status` يُظهر عملاء PipeWire (WirePlumber، gnome-shell، Mutter، xdg-desktop-portal) وجهازين صوتيين (ALSA) وثلاث كاميرات v4l2. / PipeWire, WirePlumber, GNOME Shell, Mutter and xdg-desktop-portal all run concurrently in the graph — the layering claimed by the cited docs is present on this host.
2. **الوصول إلى العتاد مقيّد بطبقة الجلسة.** فشل `libinput list-devices` في فتح كل `/dev/input/event*` برسالة `Permission denied` (24 محاولة)، بينما عقدة الصوت `/dev/snd/*` تحمل ACLs لمجموعة `audio`. هذا يطابق نموذج logind/`uaccess` لا الوصول المباشر. / libinput could not open the input event nodes while sound nodes carry group ACLs — access is mediated by the session layer.
3. **عقدة الكاميرا معروضة عبر v4l2 وlibcamera معًا** في نفس الرسم، ما يفسر اختلاف القوائم بين التطبيقات. / Camera nodes appear under both v4l2 and libcamera in the same graph, which explains why apps see different device sets.

## ما لم يجرِ / What was not measured

- لا تغيير حالة: لم أبدّل جهاز إخراج، ولا أذونات، ولا مظهرًا. القياسات قراءة فقط. / No state was changed; every command was read-only.
- لم تُختبر حدود Wayland (إعادة توزيع النوافذ، فصول الشاشة) لأن ذلك يتطلب تعديل الجلسة. / Wayland window relocation and display changes were not tested because they would alter the live session.
- لا مقارنة مع macOS: هذا مضيف Linux واحد، ومقارنته بأي بناء macOS تتطلب رصد macOS. / No macOS comparison is claimed.

**تطبيع / Normalization.** أُزيلت المسافات الزائدة في نهاية الأسطر من ملفات الالتقاط فقط (أثر تنسيق `wpctl`)؛ لم يُحذف سطر أو يُعدّل محتواه، وأُعيد إنتاج البصمات بعد التطبيع. / Trailing whitespace was stripped from the capture files only; no line was removed or edited, and digests were regenerated afterward.

**التكرار / Reproduce:** `uname -a; cat /etc/os-release; wpctl status; libinput list-devices; loginctl seat-status seat0; ls -l /dev/input/event0 /dev/snd/*`. النتيجة قد تختلف على مضيف آخر؛ استبدل الأسطر المُشار إليها بنتائج مضيفك وأعد إنتاج البصمات. / Results vary by host; re-run and re-generate the digests on the host you claim.