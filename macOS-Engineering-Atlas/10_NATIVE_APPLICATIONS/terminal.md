# `app.terminal` — Terminal

**السلوك الموثّق / Documented scope.** يعرض واجهة أوامر للنظام. / Provides command-line access.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** شغّل أمر طباعة خاليًا من الأثر وسجّل حالة خروجه. / Run a harmless output command and record its exit status.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.terminal`. [سجل الأدلة / Registry](../SOURCES.json).

## L08ah — Session and profile contracts (partial)

- `terminal.l08ah-startup`: The initial Terminal window can use a chosen profile or a stored window group.
- `terminal.l08ah-shell`: The default login shell is zsh; a custom shell can be specified by absolute path.
- `terminal.l08ah-profile-cwd`: New windows and new tabs have separate settings for profile and working directory, each supporting default or current context.
- `terminal.l08ah-tab-shortcuts`: An optional setting enables Command plus digits 1–9 to select the first nine tabs.
- `terminal.l08ah-startup-command`: A profile may specify a startup command and whether to invoke it inside the shell.
- `terminal.l08ah-exit-policy`: A profile can close on every exit, close only after clean exit, or keep the window open.
- `terminal.l08ah-close-warning`: A profile can always ask, never ask, or ask only for processes beyond the login shell and an exception list.
- `terminal.l08ah-group-layout`: A stored group preserves window arrangement, tab configuration and settings and can be selected for startup.
- `terminal.l08ah-group-restore`: The group setup offers optional restoration of remote connections and commands classified as safe to resume without confirmation; classification details are not established.
- `terminal.l08ah-profile-transfer`: Terminal profile exchange uses files with a .terminal extension and supports import or export through settings.
- `terminal.l08ah-marks`: Marks organize existing output into navigable sections, while bookmarks can identify larger selections or insert labeled markers.
- `terminal.l08ah-secure-input`: A menu toggle enables secure keyboard entry and displays a checkmark; Apple describes it as potentially preventing interception, not a universal security guarantee.
- `terminal.l08ah-finder-cwd`: Finder path-bar integration can open a Terminal window or tab at the selected folder.
- `terminal.l08ah-paste-protection`: Apple describes Terminal paste warnings and pasteboard command blocking introduced for macOS 26.4 and later; no implementation or reference-build equivalence is inferred.

### Independent Linux translation

Separate terminal emulator state, PTY/process state, per-profile settings, session layout and command authorization. Store working-directory references without assuming remote paths are local. Do not execute imported profile commands or restored sessions merely because a file was opened. Require explicit approval for executable restoration and report unknown process status rather than treating it as a clean exit. Secure input depends on the operating system and compositor; a local echo setting is not equivalent. The macOS 26.4 security description is not a claim that Linux can duplicate Apple's private services.

See [reference fixtures](../25_TEST_SCENARIOS/l08ah-terminal-fixtures.md). Remaining gaps: font and cell metrics, ANSI/Unicode behavior, keyboard mapping, scrollback limits, PTY signals, remote connection lifecycle, accessibility, command classification, secure-input effectiveness and actual reference-build measurements.
