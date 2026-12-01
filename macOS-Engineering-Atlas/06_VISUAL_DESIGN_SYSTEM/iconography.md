# `visual.iconography` — Iconography

**السلوك الموثّق / Documented scope.** أيقونة الواجهة تعبر عن إجراء أو مفهوم واحد بصورة أبسط من أيقونة التطبيق متعددة التفاصيل. / Interface icons prioritize recognizable actions over the visual richness of app icons.

**التحقق على البناء المرجعي / Reference fixture.** تحقق من الاسم المساعد ومن فهم الوظيفة في اتجاهي القراءة وعند المقاسات الصغيرة. / Review accessible labels and readability across directions and sizes.

**الأدلة / Evidence:** `visual.interface-icons`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-01 — Golden Gate experience contracts

- `g27.layered-icons`: The 27-family icon renderer increases definition and permits selectively authored refraction and layered glass effects through Icon Composer.

Independent implementation boundary: Use original or appropriately licensed layered icons. Measure mask, optical padding, silhouette, light/dark/tinted variants and label baseline separately.

[Experience plan and measurement gates](../G27_EXPERIENCE_PLAN.md). No reference-build capture.

## G27-07 — Typography, assets and scale (partial)

- `g27-07.edge-light`: The current Icon Composer documents inside/outside/automatic highlight alignment and top-origin illumination; these are authoring controls, not measured Dock lighting.
- `g27-07.variant-preview`: Icon Composer previews default, dark and mono appearances, with clear and tinted mono options, and explicitly compares macOS 26 and 27 effects.

Independent Linux candidate: Keep app identity, layered source, mask, badge and render variant independent. Use original artwork and permitted assets; compare 26/27 previews separately from stock capture.

[Typography and display handoff](../G27_07_TYPOGRAPHY_DISPLAY.md). No reference-build measurements.

## G27-18 — Visual reference and measurement

- `g27-18.apple-kit`: Apple publishes macOS 27 UI Kits for Figma and Sketch. The June 23 announcement specifies Liquid Glass updates, expanded component and state support, naming aligned with code, improved resizing, and macOS Dark Mode.
- `g27-18.catalog-index`: The external catalog is useful for discovering Apple HIG component, foundation, pattern and technology names, but each entry must be verified against current Apple primary sources.
- `g27-18.catalog-license`: The catalog README badges claim MIT code and CC BY 4.0 docs, while LICENSE names ORA 2.3 and NOTICE names ORA 1.0. Do not ingest, train on, mirror or reuse the repository until its maintainer resolves the conflicting terms.
- `g27-18.icon-extraction`: A third-party repository reports 49 extracted .icon packages and three preview PNGs. It warns reconstructed packages may differ from original Icon Composer source; use as a link-only visual lead, not an exact source asset.
- `g27-18.sf-symbols-version`: Apple's What's New page lists SF Symbols 8 beta (June 8, 2026), while the current Design Resources page labels its download SF Symbols 27. Preserve both labels and verify the downloaded app/package metadata before assigning a single version.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.sidebar-edge-accent`: macOS 27 sidebars expand to window edges while refracting app content and wallpaper; sidebar icons regain the app accent color to clarify the key window, with per-item tint support in List and Label APIs.
- `g27-19.toolbar-appearance`: In macOS, the toolbar is in the top window frame, below or integrated with the titlebar; items have no bezel. Mirror every toolbar command in the menu bar, avoid custom toolbar backgrounds/tinted controls, and keep titles concise (under 15 characters per HIG).
- `g27-19.sidebar-sizing-behavior`: macOS sidebars have small, medium and large sizes affecting row height, text and glyph size; users can change sidebar icon size in General settings. Sidebars may collapse as windows shrink; do not place critical actions at the bottom.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menu-icon-visibility`: NSMenuItem image visibility defaults to automatic, where AppKit considers system configuration; explicit hidden and visible modes exist. Do not hard-code all menu icons hidden or visible. Use familiar icons consistently within logical groups.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-tile-contract`: App tile defaults to applicationIconImage; app tile can show a short string badge but never a smaller app-icon badge. Window tile defaults to miniaturized window content with app badge. Custom contentView draws the entire tile and requires explicit display() updates.
- `g27-21.control-center-customization`: Users can add, remove, reorder and resize supported Control Center modules; pin selected controls to the menu bar. Module inventory includes AirDrop, Wi-Fi, Focus, Sound, Now Playing, Battery, Accessibility and Fast User Switching.
- `g27-21.control-center-privacy-indicators`: Menu-bar privacy indicators: orange microphone, green camera, purple system-audio recording and location arrow. Only one privacy dot appears at a time; Control Center can identify apps using sensors.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
