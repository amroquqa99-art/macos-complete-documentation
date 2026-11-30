# Preview image tools — reference fixtures (not run)

Use synthetic RGB, RGBA and tagged test images, with known dimensions and hashes. Record app build, OS, display profile, input layout and export options.

| ID | Procedure | Expected documented behavior / measurement |
|---|---|---|
| I1 | Fit a 400x200 image within 150x150 with proportional scaling | Aspect maintained; measure rounding |
| I2 | Disable resampling; alter physical print size | Detail retained; inspect pixel dimensions and density |
| I3 | Enable resampling; reduce resolution | Estimated output size changes; measure actual encoding |
| I4 | Select several thumbnails; resize, rotate and flip | Batch operation; partial failure handling unknown |
| I5 | Open export menu normally and with Option | Additional format choices; compare by OS build |
| I6 | Export JPEG and JPEG 2000 at several qualities; PDF with filter | Options available; record output and metadata |
| I7 | Remove background from JPEG, cancel and duplicate, then convert copy | PNG conversion prompt when required; check source hash and undo |
| I8 | Trace Smart Lasso boundary | Inspect extracted pixels, alpha and edge artifacts |
| I9 | Assign a test ICC profile; compare soft proof | Separate operations; inspect profile and pixel hashes |
| I10 | Apply auto levels and reset | Compare original and reset pixel data |
| I11 | Edit image description; read with VoiceOver | Description accessible; exact focus unknown |
| I12 | Change window background with transparent PNG | Visible backdrop changes; verify image unchanged |
| I13 | Switch input layouts; use zoom and remove-background shortcuts | Compare menus and focus behavior |

Candidate Linux tests model fit geometry and export consent only. No image encoder, ICC implementation or segmentation is executed. Backend validation requires pinned codec builds, color targets and independently checked output. Use explicit source preservation and report alpha loss before any conversion.
