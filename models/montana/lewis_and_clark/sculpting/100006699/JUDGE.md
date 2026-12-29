# Judge — 100006699 Shaw's Best Factory

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Stone carriage house (1890) remodelled as food-processing factory; index evidence sparse (Historic Montana summary, north alley photo caption, second floor unaltered). Footprint 9.5x9.1 m; candidate 10.1x10.1x7.5 m, close fit, steep hip roof.
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006699.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006699.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 2.5 / 2.5 / 3.0 / 4.0 (mean 3.10)
  - Final (iteration-4-judge): 3.5 / 3.0 / 3.0 / 3.5 / 4.0 (mean 3.40)
- Largest discrepancy: Visible south/west elevations near-blank (single small windows); stone read as plain beige; carriage door/dormer on north face hidden in render.
- Fix applied: Stage 4: wall baseColorFactor (stone) + light pattern; accent south tall upper windows, second west tall upper window, trim stone quoins, accent dormer glazing. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.40 < 3.5; sparse index evidence, principal north carriage facade unverified in render**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.0 / 3.5 / 4.0 (mean 3.40)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Stone bands/quoins and close footprint fit, but north carriage facade faces away/unverified and evidence sparse; visible elevations sparse.
- Verdict: **HELD**
