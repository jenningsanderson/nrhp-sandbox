# JUDGE — 92001056 Kemna, Herman, House (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3/2.5/3/4/4 = 3.30
- Largest fix (stage 4): Enlarged elliptical balcony opening, tripartite windows, tower large lights, east gambrel upper pair, oval stained glass (stage 4).
- Final scores: 3/3.5/3.5/4/4 = 3.60
- Verdict: **PASS**
- Footprint: IoU 0.86, coverage 0.98, over 28 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: Semicircular veranda, diagonal square towers w/ pyramidal caps, dark shingle, gambrel east mass match; provisional/low-confidence rectangle footprint remains a match flag for coordinator, geometry fit itself is good.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/92001056 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001056.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001056.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
