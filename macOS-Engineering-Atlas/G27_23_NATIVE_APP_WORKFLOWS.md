# G27-23 — Native application workflows and macOS 27 deltas

**Baseline:** macOS 27.2.1 Golden Gate · build `26B131` · 2026-12-01.  
**Status:** documentation/evidence expansion; no native Mac capture, calibrated measurements or runtime acceptance.

## Evidence hierarchy
Apple Support/Developer docs establish documented workflows, not exact 26B131 pixels. Apple newsroom/product imagery is official but often marketing composition. Independent reviews are qualitative leads, not numeric specification. Older support screenshots remain legacy interaction references only.

## Finder
- `g27-23.finder-ai-file-names`: Finder Settings > General > Suggest File Names enables Apple Intelligence filename suggestions in supported flows. Manual naming remains available; test device/language/region/file-type eligibility.
- `g27-23.finder-column-sizing`: MacRumors reports autosize/reset commands from a column's bottom context menu. Release-era observation only; measure on 26B131.

## Safari
- `g27-23.safari-auto-topic-groups`: Automatically Create Topics, Show Related Tabs or Never; AI topic groups remain distinct from manual Tab Groups.
- `g27-23.safari-notify-me`: Page menu > Notify Me accepts a natural-language change condition and schedule, then raises a Safari notification.
- `g27-23.safari-describe-extension`: natural-language site extension generation; review result before granting trust.
- `g27-23.safari-tab-retention-layout`: auto-close one day/week/month/manual; Separate/Compact, tab color/title and activation are independent settings.
- `g27-23.safari-notify-me-review-limits`: Ars reports hourly as fastest observed check and limits on login/dynamic pages; reviewer observation only.
- `g27-23.safari-topic-threshold-conflict`: Apple says two or more related tabs; Ars observed at least three. Unresolved until native capture.

## Mail
- `g27-23.mail-priority-messages`: Priority Messages presents time-sensitive mail; not a replacement for VIPs, rules or unread state.
- `g27-23.mail-summary-smart-reply`: AI summaries/replies are suggestions; require explicit user verification and send.
- `g27-23.mail-categories`: Primary, Transactions, Updates, Promotions; preserve access to underlying mailbox.

## Calendar
- `g27-23.calendar-natural-language-events`: Quick Event and Apple Intelligence can parse/update event details; confirm ambiguous fields before saving.
- `g27-23.calendar-scheduled-reminders`: scheduled reminders appear in day/all-day schedule, can be edited/completed; repeating instances are sequential and deleted reminders remain 30 days.
- Calendar images are Tahoe 26-era, not Golden Gate screenshots.

## Notes
- `g27-23.notes-audio-transcription`: audio inside notes with live searchable transcript.
- `g27-23.notes-audio-summary`: summary language eligibility differs from transcription.
- `g27-23.notes-markdown-interchange`: import Markdown/TXT/RTF/RTFD/HTML/ENEX; preserve folder structure; export PDF/Markdown and Copy as Markdown.
- `g27-23.notes-inline-math`: inline calculations after equals; variables documented. Linked screenshot is legacy 2024 support image.

## Photos
- `g27-23.photos-ai-editing-tools`: Clean Up, Extend and Reframe are Apple Intelligence operations, not deterministic filters.
- `g27-23.photos-nondestructive-crop`: crop affects all uses; duplicate to preserve original; test save/revert.
- `g27-23.photos-synthid-27-2`: **most** AI-created/edited images in macOS 27.2+ include hidden SynthID watermark.
- `g27-23.photos-shared-albums-27`: full-resolution sharing, filters/sorting, emoji reactions, link invites and web contributors; older albums need upgrade.

## Preview
- `g27-23.preview-background-autofill`: background removal and PDF AutoFill; AutoFill, markup signature and cryptographic signature differ.
- `g27-23.preview-usd-formats`: USD/USDA/USDC/USDZ; USD may reference external textures, USDZ is self-contained.
- `g27-23.preview-layered-file-editing`: single-layer USD edits directly; multi-layer formats save first edit to a copy.
- `g27-23.preview-rendering-workflows`: RealityKit, OpenUSD Storm, Raytracer and Photoreal; hierarchy, cameras, navigation and playback states.

## Activity Monitor
- `g27-23.activity-monitor-coverage`: CPU/GPU, memory, energy, disk, network, cache, diagnostics, process termination and refresh interval.
- Energy Impact and memory-pressure formulas are undisclosed; do not convert impact to watts or equate Linux PSI to Apple's metric.

## Exact image references
`DIRECT_IMAGE_INSPECTED` means visually inspected, not calibrated, redistributable or captured from 26B131.

| Asset | Exact image URL | Scope |
|---|---|---|
| Finder Golden Gate | https://data.mactechnews.de/594650.png | macOS 27 release-era; German UI |
| Finder Grid | https://cdn.macstories.net/images/uploads/2026/07/12/screenshot-2026-07-12-at-34436-pm-1783885502672-aa4ee3eb48.png | macOS 27 public beta |
| Safari topic groups | https://www.digitaltrends.com/tachyon/2026/05/Safari-on-all-Apple-Devices.jpg?resize=1800%2C1080 | cross-device composite |
| Safari Notify Me | https://www.apple.com/newsroom/images/2026/06/apple-unveils-next-generation-of-apple-intelligence-siri-ai-and-more/article/Apple-macOS-27-Safari-Notify-Me-260608_big.jpg.large_2x.jpg | WWDC26 marketing |
| Mail Priority | https://www.apple.com/ee/mac-studio/images/overview/apple-intelligence/priority_messages__gadfuiq0e0i2_large.jpg | Apple marketing |
| Mail search | https://images.macrumors.com/t/RaanfKCrB126QI-YWQ7TSO1lKGo%3D/2500x0/filters%3Ano_upscale%28%29/article-new/2026/03/macos-27-mail-app.jpg | macOS 27 release-era |
| Notes audio | https://help.apple.com/assets/65D6A774A895C41FFF00E6B0/65D6A775B86F84A5280B6AFD/id_ID/15bf2cda4099136e234b1543b94ca468.png | legacy 2024 support image |
| Photos AI tools | https://images.apple.com/v/os/f/images/macos/apple_intelligence/photo__e84i52ilfdiu_large.jpg | official macOS 27 marketing |
| Photos Reframe | https://photo2.tinhte.vn/data/attachment-files/2026/06/9038907_Screenshot_2026-06-11_at_16.39.10.jpg | developer beta |
| Preview | https://www.notebookcheck.org/fileadmin/Notebooks/News/_nc5/macOS27.jpg | release-era PDF view |
| Calendar event | https://help.apple.com/assets/67DB4AD617009A1F970697F4/67DB4AD747D53316F70BB655/en_US/25fa45b64fb243ea8f7a6a836dc93270.png | Tahoe 26-era support image |
| Calendar reminders | https://help.apple.com/assets/67DB4AD617009A1F970697F4/67DB4AD747D53316F70BB655/en_US/9e004a58df0c2d6fb34b9cbefe502374.png | Tahoe 26-era support image |

## Acceptance
68 app-level fixtures are defined; all **OPEN**. Zero reference captures, target captures, measurements or accepted results. Native run must record build, app versions, hardware, display scale, locale, language, region, account state, AI eligibility, permissions, sample data, capture dimensions and output hashes.

Still incomplete: exhaustive screen/menu/shortcut inventory, 26B131 geometry, motion timing, VoiceOver, RTL, errors, AI latency, CPU/GPU/energy benchmarks and region-specific availability.

## Primary sources
- https://support.apple.com/en-euro/guide/safari/ibrw1045/27.0/mac/27 · https://support.apple.com/en-ie/guide/safari/ak35p2kk9h5r/27.0/mac/27
- https://support.apple.com/en-ie/guide/mac-help/dom122pp864g/27/mac/27 · https://support.apple.com/en-lb/127257
- https://support.apple.com/en-ie/guide/mail/mlhlp1003/16.0/mac/27 · https://support.apple.com/guide/mail/welcome/mac
- https://support.apple.com/guide/calendar/add-modify-or-delete-events-icalwr13-events/mac · https://support.apple.com/guide/calendar/use-reminders-icl873b9a527/mac
- https://support.apple.com/en-gb/guide/notes/welcome/4.13/mac/27 · https://support.apple.com/en-gb/guide/notes/apdb5106e334/4.13/mac/27 · https://support.apple.com/guide/notes/import-export-and-print-notes-not201900c07/mac
- https://support.apple.com/en-euro/guide/photos/pht304c2ace6/12.0/mac/27 · https://support.apple.com/guide/photos/crop-extend-reframe-straighten-photos-videos-pht13f0918f0/mac · https://support.apple.com/en-ie/108916
- https://support.apple.com/guide/preview/view-3d-files-prvw11474/mac · https://support.apple.com/en-euro/guide/preview/prvwenxw4tm2/11.0/mac/27 · https://support.apple.com/guide/activity-monitor/welcome/10.14/mac/27
- https://sixcolors.com/post/2026/07/first-look-macos-golden-gate-public-beta/ · https://arstechnica.com/gadgets/2026/09/macos-27-golden-gate-the-ars-technica-review/
