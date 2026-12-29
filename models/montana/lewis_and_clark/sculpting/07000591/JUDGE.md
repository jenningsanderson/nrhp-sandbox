# JUDGE — 07000591 Pope, Francis and Hannah, House (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3.5/3/3/3/4 = 3.30
- Largest fix (stage 4): Four varied dormers proud on south/north slopes + fuller window rhythm (stage 4).
- Final scores: 3.5/3.5/3.5/3/4 = 3.50
- Verdict: **PASS**
- Footprint: IoU 0.83, coverage 0.99, over 41 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: TEXT-ONLY (nomination photos not digitized): multi-gabled steep Queen Anne, painted brick (cream inferred), cedar shake, belt course/cornice, rubblestone foundation per text; fenestration/dormers inferred, labeled.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/07000591 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000591.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000591.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
