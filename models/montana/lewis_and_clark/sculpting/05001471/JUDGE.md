# JUDGE — 05001471 Donovan--Mayer House (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3.5/3/3.5/4/3.5 = 3.50
- Largest fix (stage 4): Tall 2/2 windows added south/north, porch knee wall north edge, front pair proud (stage 4).
- Final scores: 3.5/3.5/3.5/4/3.5 = 3.60
- Verdict: **PASS**
- Footprint: IoU 0.79, coverage 1.00, over 42 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: Gable-front-and-wing stucco, porch in ell w/ pediment/round window, shed rear additions match photo/text.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/05001471 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001471.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001471.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
