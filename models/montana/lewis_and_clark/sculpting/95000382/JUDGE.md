# JUDGE — 95000382 Stearns Hall (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 2.5/3/3/3.5/4.5 = 3.30
- Largest fix (stage 4): Gambrel-break flashing + ridge cap to make two-stage gambrel legible, east boarded pair/door and 3 high south windows enlarged/proud (stage 4). Blind massing 2.5 revised: gambrel was coded but break was illegible in painter render.
- Final scores: 3.5/3.5/3/3.5/4.5 = 3.60
- Verdict: **PASS**
- Footprint: IoU 0.92, coverage 1.00, over 25 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: 1.5-story gambrel barn, lap siding, north shed addition full length, east central door + symmetric upper boarded windows, 2 chimneys + stovepipe match text; photo distant/unusable.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/95000382 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000382.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000382.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
