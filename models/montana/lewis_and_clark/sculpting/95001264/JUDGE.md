# JUDGE — 95001264 Appleton House No. 9 (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3.5/3/3.5/2.5/3 = 3.10
- Largest fix (stage 4): Upper-storey staggered shingle courses (roof-mat bands) over brick first floor + upper windows proud (stage 4).
- Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
- Verdict: **HELD** — held reason: mean 3.40 < 3.5 after stage-4 fix; upper shingle storey now coursed but still brick-toned (single wall texture), footprint plain rectangle with bay/porch proud (IoU 0.70) - needs two-material upper storey or coordinator waiver
- Footprint: IoU 0.70, coverage 0.97, bay/porch over 60 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: 2.5-story Queen Anne, octagonal bay/conical cap, lattice wrap porch/pediment, steep gable + rear cross gable match photo/text.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/95001264 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001264.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001264.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
- Stage-5 fix (fix-loop sculptor, same-agent, not a re-judge): two-material upper storey — solid pale shingle cladding (trim) over brick first floor incl. bay uppers and gable ends, thin course lines replacing stage-4 dark bands, upper windows proud once only. `iteration-5.png` rendered, `candidate.gltf` = stage 5 (1,946 tris). Footprint unchanged. Verdict above stands until independent re-judge.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.5 / 3.5 / 2.5 / 3.0 (mean 3.20)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Pale coursed shingle upper storey reads, but documented red-orange brick first floor renders plain tan (wall has no baseColorFactor); footprint bay/porch proud.
- Verdict: **HELD**
