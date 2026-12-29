# JUDGE — 86002931 Lincoln Lodge (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 4/3.5/4/3/2 = 3.30
- Largest fix (stage 4): Darker peeled-log wall tone, proud log courses, east gable shingle band + east windows proud (stage 4).
- Final scores: 4/3.5/4/3.5/2 = 3.40
- Verdict: **HELD** — held reason: footprintFit 2.0 < 3: Overture footprint (628 m2, 46.9x23.5 m) merges lodge with ca.1960 west addition/garage; model is correct 32x80 ft lodge only, covering 0.42 of footprint - rematch/split footprint before promotion; anchor unverified
- Footprint: IoU 0.41, coverage 0.42, over 27 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: 2-story log gable, 8 windows/floor south+north, 3/floor + gable window east, fire escape, saddle notches match text/photo.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/86002931 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002931.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002931.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
