# Photos L08v — editing reference fixtures (not run)

Use synthetic media in a disposable library. Record exact OS/app build, color profile, bit depth, source hashes, render hashes and time. Keep source originals independently backed up.

| ID | Procedure | Documented oracle / unknown |
|---|---|---|
| V1 | Edit synthetic image, export unmodified original, revert | Original retained; compare bytes and metadata |
| V2 | Duplicate then edit copy | Separate editable version; storage deduplication unknown |
| V3 | Hold M or Compare, then release | Transient original preview then edited view |
| V4 | Copy edits to two items with existing adjustments | Multi-target support; merge and exclusion semantics unknown |
| V5 | Duplicate a Live Photo as full asset and as still | Both variants offered |
| V6 | Apply color adjustment, retouch, red-eye and markup separately to Live Photo | General edits affect both; specified exceptions still-only |
| V7 | Trim Live Photo, change key frame, mute | Inspect frame bounds, audio and key selection |
| V8 | Switch Loop/Bounce/Long Exposure/Off then revert | Modes and original restoration; exact effect algorithm unknown |
| V9 | Select up to six colors; vary H/S/L and Range | Controls supported; masks and transfer function unknown |
| V10 | Change levels black/shadow/midtone/highlight/white | Control inventory; sample output ramp |
| V11 | Adjust RGB and individual-channel curves; sample reference points | Supported controls; interpolation unknown |
| V12 | Change filter strength, undo, reopen | Saved automatically; exact commit and undo timing unknown |
| V13 | Adjust supported Photographic Styles tone/color/intensity, reset | Controls for eligible captures; eligibility of converted files unknown |
| V14 | Double-click individual adjustment slider | Reset individual adjustment |
| V15 | Compare darktable history-stack selective paste modes | Independent backend only; no Apple-equivalence claim |
| V16 | Traverse adjustment controls with VoiceOver and keyboard | Focus/announcements unknown |

The independent policy model does not render pixels, read files, manipulate actual videos or validate macOS. Reference fixtures require a Mac.
