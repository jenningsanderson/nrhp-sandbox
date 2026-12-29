# Judge — 95000536 Cuthbert, D. H., House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: 2.5-story Queen Anne red brick, slate foundation, hipped main block + gable rear wing, full 2-story octagonal south bay, wraparound porch with pedimented gable, projecting gable dormer/balconet, oval window angled NE corner. Footprint 20.9x18.8 m; candidate 23.3x21.2x11.7 m (porch/bay beyond footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000536.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000536.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 3.0 / 3.5 / 2.0 / 3.0 (mean 3.00)
  - Final (iteration-4-judge): 3.5 / 3.5 / 4.0 / 4.0 / 3.0 (mean 3.60)
- Largest discrepancy: Red brick rendered beige; octagonal bay glazing and balconet not readable; oval window weak.
- Fix applied: Stage 4: wall baseColorFactor (red brick) + light pattern; accent bay glazing both floors, balconet rail/posts, trim oval-window ring. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **publishable**
