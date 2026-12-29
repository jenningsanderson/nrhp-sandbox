# Judge — 93001448 House of the Good Shepherd Historic District

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: District; model is convent only: 1.5-story brick Second Empire, mansard second story with windows interrupting it, hipped cap, east square bay, wrap porches NE/SE, relieving arches/rosettes, field-stone foundation, west rear addition. Footprint 8.4x15.0 m; candidate 13.6x15.2x8.2 m (bay/porches east, addition west); anchor verified=False in sculpt.py.
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001448.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001448.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 3.0 / 3.0 / 2.0 / 3.0 (mean 2.80)
  - Final (iteration-4-judge): 3.0 / 3.0 / 3.5 / 4.0 / 3.0 (mean 3.30)
- Largest discrepancy: Brick rendered beige; mansard + hipped cap merged into one steep roof slab, house reads taller than 1.5 stories; rosettes/keystones invisible.
- Fix applied: Stage 4: wall baseColorFactor (brick) + light pattern; trim cornice frame separating mansard from hipped cap, west eave band, east relieving-arch keystones. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.30 < 3.5; district incomplete (convent only) and anchor unverified**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.0 / 3.5 / 3.5 / 4.0 / 3.0 (mean 3.40)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Mansard dormers/rosettes/foundation/porches improved, but mansard+hip still merge tall; convent-only district and unverified anchor remain.
- Verdict: **HELD**
