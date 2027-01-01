---
nrhp_ref: '83000393'
name: Perry, T. B., House
state: iowa
county: Monroe
city: Albia
address: 212 Benton Ave., W.
gers_id: 19859fd7-4382-47c6-826a-6ea728983457
status: held
verdict: held
held_reason: "independent re-judge stage-5 below bar (mean 2.78); merged too-big footprint unchanged; mass still bulky vs tall narrow house, open porch/balcony now legible but underscaled"
lon: -92.8062321
lat: 41.0265333
eave_height_m: 7.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000393.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000393.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000393
quality:
  verdict: held
  score: 2.78
  mean: 2.78
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.2, materials_color: 3.2, footprint_fit: 1.5}
  footprint_fit: 1.5
  footprint_problem: too-big
  held_reason: "independent re-judge stage-5 below bar (mean 2.78); merged too-big footprint unchanged; mass still bulky vs tall narrow house, open porch/balcony now legible but underscaled"
  review_status: "independent re-judge stage-5 (not sculptor), 2026-12-31"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.8062321
  lat: 41.0265333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000a00000092b64ce19c3357c0650ffe8f5d834440369b7dd4953357c08f8eab915d83444096babfd5953357c01234c1cb67834440be30992a983357c01234c1cb67834440f4d02d2a983357c06d0f311466834440a65e5c4f993357c06d0f31146683444070bec74f993357c041b22550698344408196ae609b3357c0acf24e4f69834440277623e29c3357c0019bbd7d6783444092b64ce19c3357c0650ffe8f5d834440
publishable: false
---

# 83000393 - Perry, T. B., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, candidate; stage 4 was the judge gate, no model). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos. No generic generator, no photo textures, no Mapillary used. Index/county README not touched. Status **held**, verdict **held**, held pending independent re-judge after the stage-5 fix; scores above are the stage-3 independent judge's, unchanged until re-judged.

## Evidence

1877-78 Dunham & Jordan High Victorian eclectic, 2.5-story Greek-cross brick house, main block 26.5x52 ft, low stone foundation, stone water table, polychrome two-colour brick, slate (orig. wood shingle) complex roof: 5 dormers, hip/deck + gable roofs, finials/pendants, eave brackets/frieze, bargeboards, wrap-around porches facade+rear, facade gable balcony, Gothic tracery porch millwork, one chimney corbelled cap. Photos: looking SW, north+east elevations, steep cross-gables, 1-story wrap porch, tall narrow sash, entry gable east.

## Match decision / footprintProblem

footprintProblem: **too-big**. Matched GERS `19859fd7-4382-47c6-826a-6ea728983457` v1 retained (see Gaps). FOOTPRINTS in sculpt.py carries gersId/version/outline; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows at nomination bay counts.
3. Materials/refinement: bands/cornice/water table, texture and wall colour.
4. Judge gate: independent judge below bar (see JUDGE.md); no geometry change.
5. Stage-5 fix (judge largest discrepancy: open porch/balcony legibility + bulk): removed solid porch side walls — wrap porches are now deck + columns + Gothic-tracery frieze/drops + rail only; Greek-cross E-W arm slimmed 8.0→6.8 m; facade balcony deck enlarged with front+return rails and corbels; five dormers moved proud of the roof slopes and enlarged; polychrome brick band, legible finials and stepped north-gable bargeboard added. Merged too-big footprint unchanged (identity sound, size wrong). Candidate = stage 5.

## Palette / heights

Eave 7.2 m, total 12.0 m (nomination dimensions where given, else photo proportion).

## Gaps

- Matched Overture footprint is a 36x40 m merged block (1,283 m2, OSM) far larger than the 26.5x52 ft house - evidently merged with neighbouring/hospital buildings east; house modelled at NRHP-point position within it, footprint_problem too-big. Exact Greek-cross arm dimensions, dormer placement per slope and porch extents inferred from photos/text; rear elevation not photographed in pages viewed.
- Independent re-judge of the stage-5 candidate still owed; scores above are the stage-3 independent judge's and do not yet reflect the fix round.

## Re-Judge — stage 5 (independent, 2026-12-31)

Independent re-judge agent (not the sculptor; session 9b845ff4-22ff-4c80-bb98-956ed90c320a), Iowa W3-10. Evidence: `render.png` stage-5 render (candidate.gltf verified byte-identical to `rounds/stage-5.gltf` by sha256) vs NPS nomination text/photos from cache only (no new NPS fetch, no Overpass), README/JUDGE.md stage-3 scores and stage-5 fix description. No sculpt edits made by judge.

Scores (massing_roof / openings_bays / features / materials_color / footprint_fit): 3.0 / 3.0 / 3.2 / 3.2 / 1.5 — mean 2.78. Pass bar mean ≥3.5, none <3, footprint_fit ≥3: **FAIL — held, ships with quality noted, publishable false**. footprint_problem: too-big.

Stage-5 fix verified in render: porch side walls gone (deck/columns/rail/frieze), balcony with return rails and corbels reads, dormers proud, finials/bargeboard/polychrome band present, cross arm slimmed. Regression/detail: openings regular, no statue/spire substitution, chimney corbelled cap present; no regression vs stage 3. Still bulky near-square mass against photo's tall 26.5x52 ft Greek-cross house, porch reads small, tracery tokenised, and 1,283-1,290 m2 merged footprint is unchanged. Largest discrepancy: footprint too-big, then bulk/porch scale. Next: footprint rematch/split if possible; otherwise slim further and enlarge wrap porch.
