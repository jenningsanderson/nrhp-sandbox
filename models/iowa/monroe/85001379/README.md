---
nrhp_ref: '85001379'
name: Elbert-Bates House
state: iowa
county: Monroe
city: Albia
address: 106 2nd Ave., W.
gers_id: 4b400914-daae-4397-bb9b-a4e85a06da77
status: held
verdict: held
held_reason: "independent re-judge stage-5 below bar (mean 3.36); mean below 3.5; solarium sash/hoodmold profile tokenised, footprint borderline rectangle"
lon: -92.8099
lat: 41.0249442
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001379
quality:
  verdict: held
  score: 3.36
  mean: 3.36
  scores: {massing_roof: 3.5, openings_bays: 3.4, features: 3.6, materials_color: 3.3, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: none
  held_reason: "independent re-judge stage-5 below bar (mean 3.36); mean below 3.5; solarium sash/hoodmold profile tokenised, footprint borderline rectangle"
  review_status: "independent re-judge stage-5 (not sculptor), 2026-12-31"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.8099
  lat: 41.0249442
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000006f2f698cd63357c06b44300e2e834440a5d8d138d43357c03cc093162e83444076543541d43357c0d3f6afac348344403fabcc94d63357c0d3f6afac348344406f2f698cd63357c06b44300e2e834440
publishable: false
---

# 85001379 - Elbert-Bates House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, candidate; stage 4 was the judge gate, no model). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos. No generic generator, no photo textures, no Mapillary used. Index/county README not touched. Status **held**, verdict **held**, held pending independent re-judge after the stage-5 fix; scores above are the stage-3 independent judge's, unchanged until re-judged.

## Evidence

1873-75 Italianate brick, faces north, main block 36x27 ft narrow facade, 3-rank asymmetrical facade, west 2-story projection 7x19 ft, south 2-story wing 18x30 ft, east 1-story bisected-octagonal bay (3 windows, concave metal roof, cresting), SE 2-story solarium 12x30 ft (1917-18, brick columns, ribbon windows 5/1), stone ashlar foundation/water table, running-bond brick, stone sills + heavy cast hoodmolds false keystones, 2/2 sash, inset double-door entry transom, 3 interior brick chimneys, low hipped roofs with decks standing-seam metal, full-width north deck (orig. porch non-extant), enclosed west porch spindle columns/brackets/dentils, brackets+dentils eaves, white-painted mill/stonework. Carriage house separate, not modelled. Photos to SW/NW/SE.

## Match decision / footprintProblem

footprintProblem: **none**. Matched GERS `4b400914-daae-4397-bb9b-a4e85a06da77` v4 retained (see Gaps). FOOTPRINTS in sculpt.py carries gersId/version/outline; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows at nomination bay counts.
3. Materials/refinement: bands/cornice/water table, texture and wall colour.
4. Judge gate: independent judge below bar (see JUDGE.md); no geometry change.
5. Stage-5 fix (judge largest discrepancy: facade/east bay rhythm + hoodmold detail): explicit false keystones and stone sills on north/east arch windows, entry surround pilasters; solarium ribbon rebuilt as six sash between brick piers (east) and three between piers (south) with ribbon sill bands; east bay given its third window and a cresting rail; dentil rows north/east, west-porch spindle frieze, extra brackets. Footprint fit unchanged (none, borderline rectangle). Candidate = stage 5.

## Palette / heights

Eave 7.0 m, total 9.2 m (nomination dimensions where given, else photo proportion).

## Gaps

- ML rectangle 12.1x22.3 m encompasses main+wing+solarium complex; internal offsets of wing/solarium/projection approximated from text dimensions within it. Hoodmold profile tokenised by arch windows; solarium ribbon subdivisions and rear elevations inferred. Carriage house (2nd contributing building) outside matched footprint, not modelled.
- Independent re-judge of the stage-5 candidate still owed; scores above are the stage-3 independent judge's and do not yet reflect the fix round.

## Re-Judge — stage 5 (independent, 2026-12-31)

Independent re-judge agent (not the sculptor; session 9b845ff4-22ff-4c80-bb98-956ed90c320a), Iowa W3-10. Evidence: `render.png` stage-5 render (candidate.gltf verified byte-identical to `rounds/stage-5.gltf` by sha256) vs NPS nomination text/photos from cache only (no new NPS fetch, no Overpass), README/JUDGE.md stage-3 scores and stage-5 fix description. No sculpt edits made by judge.

Scores (massing_roof / openings_bays / features / materials_color / footprint_fit): 3.5 / 3.4 / 3.6 / 3.3 / 3.0 — mean 3.36. Pass bar mean ≥3.5, none <3, footprint_fit ≥3: **FAIL — held, ships with quality noted, publishable false**. footprint_problem: none.

Stage-5 fix verified: false keystones/sills on arched north/east windows, entry pilasters, solarium ribbon as six sash between brick piers (east) and three (south) with sill bands, east octagonal bay third window + cresting rail, dentils and west-porch spindle frieze. Regression/detail: regular Italianate bays, hoodmolds read, no regression; solarium panes still overscaled/full-height vs 5/1 ribbon in photo and hoodmold profile is tokenised, north deck/porch legibility weak in render. Brick, low hipped decks, chimneys plausible. Footprint rectangle encompasses complex, fit 3.0/none. Largest discrepancy: solarium sash proportion and facade entry/hoodmold depth. Next fix those, then re-judge.
