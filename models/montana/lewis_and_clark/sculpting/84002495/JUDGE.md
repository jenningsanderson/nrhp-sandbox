# Judge — 84002495 Murphy, John T., House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: 1.5-story intersecting-gable front, full 2-story rear, wrap porch paired Doric columns, rubble foundation, shed dormer, south fixed-glass bay, hipped kitchen + exterior chimney west. Footprint 27.9x15.4 m; candidate 31.5x16.3x8.1 m (kitchen/chimney west, steps east beyond footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002495.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002495.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 3.0 / 3.5 / 3.5 / 3.0 (mean 3.30)
  - Final (iteration-4-judge): 3.5 / 3.5 / 4.0 / 4.0 / 3.0 (mean 3.60)
- Largest discrepancy: Intersecting gables merged into one dark slab in iteration-3; east attic read as single wide opening; shed dormer glazing invisible.
- Fix applied: Stage 4: trim ridge caps on front/rear/cross gables, paired east attic windows, accent shed-dormer glazing; wall baseColorFactor + light pattern texture. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **publishable**
