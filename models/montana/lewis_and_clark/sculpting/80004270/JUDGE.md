# JUDGE — 80004270 Cathedral of Saint Helena (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 4.5/3/4/4.5/4.5 = 4.10
- Largest fix (stage 4): Two-tier aisle/clerestory gothic windows enlarged/proud (5 bays), tower flank lancets, west gablet (stage 4).
- Final scores: 4.5/3.5/4/4.5/4.5 = 4.20
- Verdict: **PASS**
- Footprint: IoU 0.93, coverage 0.97, over 64 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: Tawny limestone, red-tile steep roofs, cruciform plan, twin 250 ft spires, apse/transepts/chapels, rose/portals match text/photo; statuary simplified niches.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/80004270 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004270.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004270.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
