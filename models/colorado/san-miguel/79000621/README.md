---
nrhp_ref: '79000621'
name: Smuggler-Union Hydroelectric Power Plant
state: colorado
county: san-miguel
city: Telluride
address: SE of Telluride at Bridal Veil Falls
gers_id: 47a16e0e-45b8-410c-a5dd-1e99862aaf75
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.769478375
lat: 37.9192907
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000621
sculpt: sculpt.py
anchor:
  lon: -107.769478375
  lat: 37.9192907
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006acb6f873cf15ac0131ca89dabf54240d5daea283df15ac006f2ecf2adf542409d11a5bd41f15ac02b5e7699abf54240d3e2e71a41f15ac0699c3c1ba8f542406acb6f873cf15ac0131ca89dabf54240
  bbox:
  - -107.7696375
  - 37.9191927
  - -107.7693194
  - 37.919371
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 1.5
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000621 — Smuggler-Union Hydroelectric Power Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive match, tripartite division approximate. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Tripartite: 2.5-story generator/transformer plant, one-story cookhouse, 1.5-story residence; irregular, main facade ten bays, concrete and wood; generator side two bays + gable single window, brick chimney through roof apex, semi-polygonal projection main facade semi-conical roof; residence rectangular hipped roof two dormers chimney; small rectangular cookhouse between; concrete foundation five tall semicircular fan windows generating room; pitched roof/conical spire tar shingles, tower projection imitated residence.

## Match decision

Chosen GERS `47a16e0e-45b8-410c-a5dd-1e99862aaf75` v1, score 28.2, dist 11.8 m,
area 276.4 m², sources OpenStreetMap. score28.2 dist11.8m area276m2 named Bridal Veil Falls Power Station (common name in nomination) 27.6x12.1m; assumptive <=25m.
Anchor = footprint ring vertex-mean (-107.769478375, 37.9192907), never the NRHP point
(-107.76953687799994, 37.919098441000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.0×11.5 m block on footprint axes (u at 26°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 8.2 m / total 11.0 m from nomination form and photo proportion.
Wall [0.72, 0.68, 0.62, 1] roof [0.38, 0.34, 0.3, 1] accent [0.88, 0.85, 0.78, 1] texture concrete.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 79000621 Smuggler-Union Hydroelectric Power Plant (san-miguel, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/1.5/2.5/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Tripartite generator/cookhouse/residence massing approximated, but ten-bay main facade, five tall semicircular fan windows and semi-polygonal conical projection are almost absent.
footprintProblem: none

NPS photo is distant complex/landscape; judged vs Section 7. Assumptive named footprint. Concrete/wood palette plausible.
