# الفهرس الهندسي / Engineering index

| Component / المكوّن | Search terms / مصطلحات البحث | Specification / المواصفة | Translation / إعادة التنفيذ |
|---|---|---|---|
| `shell.dock` | auto-hide, magnification, bounce, badgeLabel, NSDockTile, Separate Spaces, تصغير، تكبير، إخفاء | [Dock](05_DESKTOP_SHELL/dock.md) · [Motion](08_MOTION_AND_ANIMATION/dock.md) · [Tokens](23_DESIGN_TOKENS/dock.json) · [States](24_STATE_MACHINES/dock.json) | [Linux Dock](19_LINUX_IMPLEMENTATION/dock.md) |
| `arch.xnu` | Darwin, Mach, BSD, IOKit, osfmk, libsyscall, نواة | [XNU](04_SYSTEM_ARCHITECTURE/xnu.md) | |
| `app.finder` | Gallery, Column view, Smart Folder, preview, tags, وسوم | [Finder](10_NATIVE_APPLICATIONS/finder.md) | |
| `shell.spotlight` | Quick Look, Quick Actions, Command-Space, البحث | [Spotlight](05_DESKTOP_SHELL/spotlight.md) | |
| `app.system-settings` | panes, Desktop & Dock, preferences, إعدادات | [System Settings](10_NATIVE_APPLICATIONS/system-settings.md) | |

- [كل المعرّفات / Full discovery catalog](28_COVERAGE_MATRIX/components.csv)
- [سجل التغطية والعلاقات / Coverage and evidence relations](28_COVERAGE_MATRIX/README.md)
- [إدارة النوافذ وSpaces / Window management and Spaces](07_WINDOW_MANAGEMENT/README.md)
- [سطح المكتب وشريط القوائم / Desktop Shell and menu bar](05_DESKTOP_SHELL/README.md)
- [النظام البصري والقيم التصميمية / Visual design and tokens](06_VISUAL_DESIGN_SYSTEM/README.md)
- [معمارية النظام / System architecture](04_SYSTEM_ARCHITECTURE/README.md)
- [الحركة والتفاعلات الدقيقة / Motion and microinteractions](08_MOTION_AND_ANIMATION/README.md)
- [الملفات والبيانات / File system and data](11_FILE_SYSTEM/README.md)
- [خدمات النظام / System services](12_SYSTEM_SERVICES/README.md)
- [الإدخال والإيماءات / Input and gestures](09_INPUT_AND_GESTURES/README.md)
- [الإتاحة والتوطين / Accessibility and localization](16_ACCESSIBILITY/README.md)
- [التطبيقات الأصلية / Native apps](10_NATIVE_APPLICATIONS/README.md)
- [صوت النظام / System sound](17_SOUND_DESIGN/README.md)
- [العتاد والتكامل / Hardware integration](13_HARDWARE_INTEGRATION/README.md)
- [منظومة Apple / Apple ecosystem](15_APPLE_ECOSYSTEM/README.md)
- [الأمان والخصوصية / Security and privacy](14_SECURITY_AND_PRIVACY/README.md)
- [الحالات الطرفية / Edge cases](18_EDGE_CASES/README.md)
- [اختصارات وإيماءات النوافذ / Window shortcuts and gestures (CSV)](09_INPUT_AND_GESTURES/window-shortcuts.csv)
- [سيناريوهات اختبار النوافذ / Window-management fixtures](25_TEST_SCENARIOS/window-management.md)
- [سيناريوهات العتاد / Hardware fixtures](25_TEST_SCENARIOS/hardware.md)
- [سيناريوهات الصوت / Sound fixtures](25_TEST_SCENARIOS/sound.md)
- [سيناريوهات الأمان والخصوصية / Security and privacy fixtures](25_TEST_SCENARIOS/security-privacy.md)
- [سيناريوهات المنظومة / Ecosystem fixtures](25_TEST_SCENARIOS/ecosystem.md)
- [حالات طرفية قابلة للتنفيذ / Edge-case fixtures](25_TEST_SCENARIOS/edge-cases.md)
- [طبقة ترجمة Linux / Linux translation layer](19_LINUX_IMPLEMENTATION/README.md)
- [قياسات مضيف Linux مُسمّاة / Named Linux host measurements](19_LINUX_IMPLEMENTATION/host-evidence/fedora-45-gnome-measurements.md)
- [التطور التاريخي / Historical evolution](20_HISTORICAL_EVOLUTION/README.md)
- [التاريخ حسب الإصدار / Release timeline](../docs/history/macos-version-timeline.md)
- [الأدلة المرئية المحلية / Vendored visual evidence](21_EVIDENCE_LIBRARY/README.md)
- [الفجوات المعروفة / Known unknowns](29_KNOWN_UNKNOWNS/README.md)
- [حزمة الالتقاط المرجعي / Reference capture kit](30_REFERENCE_CAPTURE/README.md)
- [حالة التنفيذ / Checkpoint](CHECKPOINT.md)
- [المهام المتبقية / Remaining tasks](TASKS.md)

- [Golden Gate 27 experience parity — current priority](G27_EXPERIENCE_PLAN.md)
- [Golden Gate component queue (CSV)](G27_EXPERIENCE_QUEUE.csv)

- [G27 external source federation](21_EVIDENCE_LIBRARY/G27_SOURCE_FEDERATION.md) — AI-readable source/visual route for every catalog ID.
- [G27-13 display, release and benchmark evidence](G27_13_DISPLAY_AND_RELEASE_EVIDENCE.md)

- [G27-14 typed evidence and interaction contracts](G27_14_TYPED_EVIDENCE_AND_INTERACTION.md) · [Machine-readable typed graph](21_EVIDENCE_LIBRARY/g27-typed-evidence.json)

- [G27-15 Native app state contracts and gallery resolver](G27_15_NATIVE_APP_STATES_AND_GALLERY.md)
- [G27-16 scoped native application inventory](G27_16_NATIVE_INVENTORY.md) · [Machine-readable register](21_EVIDENCE_LIBRARY/g27-native-inventory.json)

- [G27-17 control microstates](G27_17_CONTROL_MICROSTATES.md) · [Machine-readable fixture register](23_DESIGN_TOKENS/g27-control-microstates.json)
- [G27-18 visual measurement and image source audit](G27_18_VISUAL_MEASUREMENT.md) · [Visual reference registry](23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol (45 fixtures)](23_DESIGN_TOKENS/g27-18-measurement-protocol.json)
- [G27-19 window chrome, toolbars, sidebars and Liquid Glass](G27_19_WINDOW_GLASS_CHROME.md) · [Window chrome contracts and 44 fixtures](23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json)
- [G27-20 menu bar, app menus and status extras](G27_20_MENU_BAR_MENUS.md) · [Menu-bar contract and 44 fixtures](23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json)
- [G27-21 Dock, Control Center, Notification Center, Spotlight and Siri AI](G27_21_DOCK_OVERLAYS_SPOTLIGHT.md) · [System overlay contracts and 67 fixtures](23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json)
- [G27-22 Continuity, iCloud and cross-device behavior](G27_22_CONTINUITY_AND_ICLOUD.md) · [Feature contracts, compatibility matrix, exact image references and 66 fixtures](23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json)
- [G27-23 native application workflows and macOS 27 deltas](G27_23_NATIVE_APP_WORKFLOWS.md) · [Machine-readable contracts, exact image links and 68 fixtures](23_DESIGN_TOKENS/g27-23-native-app-contracts.json)
- [G27-24 Security, privacy and trust boundaries](G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json)
