# JUDGE — 14000080 Haight-Bridgwater House (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3.5/3.5/3/4/3 = 3.40
- Largest fix (stage 4): Enclosed-entry door/side pair and back-porch ribbon windows proud, SE tall 1/1, half-wall cap (stage 4).
- Final scores: 3.5/4/3.5/4/3 = 3.60
- Verdict: **PASS**
- Footprint: IoU 0.74, coverage 0.94, over 31 m2 (footprint merges house+garage/yard) (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: TEXT-ONLY (photos not digitized): 24x42 ft clapboard, hipped roof w/ gabled peak, north gable kitchen extension, shed entry, hipped back porch, stovepipe per text; colour inferred.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/14000080 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000080.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000080.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
