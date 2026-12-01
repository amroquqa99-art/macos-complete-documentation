# `ecosystem.universal-clipboard` — Universal Clipboard

**السلوك الموثّق / Documented behavior.** تميّز الحافظة المشتركة بين انتقال نص أو وسائط والنسخ الكامل للملفات. لا تفترض زمن صلاحية ثابتًا. / Shared clipboard and local pasteboard are distinct, and whole-file transfer has separate requirements.

**رصد مرجعي / Reference fixture.** انسخ نصًا اصطناعيًا، اختبر لصقه محليًا ثم بعيدًا وسجّل الحالات. / Compare local and peer paste with synthetic input.

**الأدلة / Evidence:** `ecosystem.clipboard`, `input.pasteboard-api`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.universal-clipboard-lifetime`: Universal Clipboard behaves like ordinary copy/paste across eligible nearby Apple devices; copied content is available only for a short time. Text and media sharing is distinct from whole-file Mac-to-Mac transfer, which has a separate minimum OS requirement.

[Full feature matrix, image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
