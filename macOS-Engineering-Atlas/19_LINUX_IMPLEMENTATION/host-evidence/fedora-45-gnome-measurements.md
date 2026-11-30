# قياسات مضيف Linux مُسمّى / Named Linux host measurements

**الحالة / State:** `VERIFIED_EMPIRICAL` — بيانات ملاحَظة على مضيف فعلي واحد، قراءة فقط، بتاريخ 2026-11-30. لا تقيس هذه الوثيقة سلوك macOS؛ هي أساس مقارنة طبقة الترجمة. / Empirical, read-only observations from one real host on 2026-11-30. Nothing here measures macOS behavior.

| بند / Item | قيمة / Value |
|---|---|
| Host / المضيف | Fedora Linux 45 (Workstation Edition), kernel `7.3.6-300.fc45.x86_64`, `x86_64` |
| Session | Wayland (`XDG_SESSION_TYPE=wayland`, `WAYLAND_DISPLAY=wayland-0`). العملاء الظاهرون في الرسم: WirePlumber و`gnome-shell` وMutter و`xdg-desktop-portal` و`GNOME Volume Control Media Keys`؛ الأرقام بين قوسين إلى جانب كل عميل هي إصدار PipeWire 1.6.12، لا إصدار GNOME |
| Audio server | PipeWire 1.6.12، بمعرّف جلسة (cookie) 2420144547، وWirePlumber عامل (`pid 3935`). لا يظهر `pipewire-pulse` في قائمة العملاء الستة عشر، فلا يُدّعى أنه عامل |
| الدليل / Evidence | `host-capture.txt` (SHA-256 `7c5e81abdbbc3299353f994e406d7f31b5779776b759ae2de6848c551be294cf`)، `host-graph.txt` (SHA-256 `3a27b940dd8d6370ab9809604441302d212317d61955e389c32b4800aa66167a`) |

## ما ثبت فعليًا / What was established

1. **التوزيع الطبقي موجود على هذا المضيف:** يعمل WirePlumber وgnome-shell وMutter و`xdg-desktop-portal` كعملاء في الرسم نفسه، وجهازان صوتيان ALDA وعقدتا كاميرا `v4l2` وعقدة `libcamera`. / WirePlumber, gnome-shell, Mutter and xdg-desktop-portal run concurrently in the graph, alongside two ALSA audio devices, two `v4l2` camera nodes and one `libcamera` node.
2. **الوصول إلى العتاد مقيّد بطبقة الجلسة.** فشل `libinput list-devices` في فتح كل `/dev/input/event*` برسالة `Permission denied` (24 محاولة)، بينما عقدة الصوت `/dev/snd/*` تحمل ACLs لمجموعة `audio`. هذا يطابق نموذج logind/`uaccess` لا الوصول المباشر. / libinput could not open the input event nodes while sound nodes carry group ACLs — access is mediated by the session layer.
3. **عقدة كاميرا `libcamera` إلى جانب عقدتي `v4l2`** في الرسم نفسه. / One camera node appears as `libcamera` next to two `v4l2` nodes in the same graph, which explains why different apps list different camera sets.

## ما لم يجرِ / What was not measured

- لا تغيير حالة: لم أبدّل جهاز إخراج، ولا أذونات، ولا مظهرًا. القياسات قراءة فقط. / No state was changed; every command was read-only.
- لم تُختبر حدود Wayland (إعادة توزيع النوافذ، فصول الشاشة) لأن ذلك يتطلب تعديل الجلسة. / Wayland window relocation and display changes were not tested because they would alter the live session.
- لا مقارنة مع macOS: هذا مضيف Linux واحد، ومقارنته بأي بناء macOS تتطلب رصد macOS. / No macOS comparison is claimed.

**تطبيع / Normalization.** أُزيلت المسافات الزائدة في نهاية الأسطر من ملفات الالتقاط فقط (أثر تنسيق `wpctl`)؛ لم يُحذف سطر أو يُعدّل محتواه، وأُعيد إنتاج البصمات بعد التطبيع. / Trailing whitespace was stripped from the capture files only; no line was removed or edited, and digests were regenerated afterward.

**التكرار / Reproduce:** الأوامر التي أنتجت `host-capture.txt`: `uname -a; cat /etc/os-release; wpctl status; libinput list-devices; loginctl`. والأوامر التي أنتجت `host-graph.txt`: `loginctl seat-status seat0; ls -l /dev/input/event0 /dev/snd/*; pw-cli info 0; wireplumber --version; udevadm info -q all /dev/input/event0`. النتيجة قد تختلف على مضيف آخر؛ استبدل الأسطر المُشار إليها بنتائج مضيفك وأعد إنتاج البصمات. / Re-run and re-generate the digests on the host you claim.