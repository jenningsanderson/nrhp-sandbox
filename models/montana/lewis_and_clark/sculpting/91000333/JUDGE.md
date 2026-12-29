# Judge — 91000333 Olsen House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Front east 2-story Italianate bluestone/limestone, low-pitched hip, deep single-bracketed eaves, full-width porch Tuscan columns in groups on stone piers, oval window, Palladian dormer; rear west 2.5-story gabled stone wing, arched brick lintels, ashlar chimneys, one-story laundry west. Footprint 15.9x10.6 m; candidate 21.9x11.2x9.6 m (porch east, laundry west beyond footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000333.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000333.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 3.0 / 3.5 / 2.0 / 3.0 (mean 3.00)
  - Final (iteration-4-judge): 3.5 / 3.0 / 4.0 / 4.0 / 3.0 (mean 3.50)
- Largest discrepancy: Bluestone rendered beige (largest material miss in tranche); bracketed eaves, porch piers and oval window weak.
- Fix applied: Stage 4: wall baseColorFactor (bluestone blue) + light ashlar pattern; bracket rows east/south, stone porch piers, trim oval-window ring. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **publishable**
