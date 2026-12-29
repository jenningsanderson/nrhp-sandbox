# JUDGE — 92001761 Porter Flats Apartments (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 4/3.5/4/4/4 = 3.90
- Largest fix (stage 4): Wing/rear 3-per-floor arched fenestration + entry sidelights added (stage 4).
- Final scores: 4/4/4/4/4 = 4.00
- Verdict: **PASS**
- Footprint: IoU 0.81, footprint coverage 1.00, overhang/porch over 42 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: 3-story red brick, hip+gables over octagonal bays, recessed entry, stacked balconies match photo/text; side windows segmental-arch approximated as arch.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/92001761 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001761.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001761.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
