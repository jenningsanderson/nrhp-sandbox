# JUDGE — 82000593 Appleton House No. 13 (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3/2.5/2.5/3.5/3 = 2.90
- Largest fix (stage 4): Re-placed 3 gabled dormers + square porch dormer proud on south slope (stage-3 dormers sat north of ridge, buried); south windows proud.
- Final scores: 3/3/3/3.5/3 = 3.10
- Verdict: **HELD** — held reason: mean 3.10 < 3.5 after stage-4 fix; three gabled dormers still largely buried in sweeping south roof and chimneys oversized/tall vs 'three short brick chimneys' - needs non-additive roof/dormer/chimney rework
- Footprint: IoU 0.74, coverage 1.00, bays/porch proud over 43 m2 (plain-rectangle footprint) (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: Shingle 2.5-story, rounded SW bay/balcony, chamfered bays, engaged porch present; dormer/balcony detail weak in render.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/82000593 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000593.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000593.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
- Stage-5 fix (fix-loop sculptor, same-agent, not a re-judge): non-additive roof/dormer/chimney rework as held reason required — sweeping slope re-pitched to main eave, 3 gabled dormers proud just below apex, square porch dormer + balcony proud, 3 short brick chimneys (west double-stack on ridge) with cylindrical metal extensions; duplicate stage-2/4 dormers and tall stage-3 chimneys suppressed at stage 5. `iteration-5.png` rendered, `candidate.gltf` = stage 5 (1,532 tris). Verdict above stands until independent re-judge.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.5 / 3.5 / 3.0 (mean 3.30)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Dormers proud below apex and short chimneys fixed; visible openings sparse and wall identity beige in preview.
- Verdict: **HELD**
