---
nrhp_ref: '82003712'
name: Parkinson, Amos, House
state: oklahoma
county: wagoner
city: Wagoner
address: 601 N. Parkinson
gers_id: 8ee93625-b213-46cc-9cfd-8411ddb03ab3
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held: nearest candidate dist21.8m score18.2
  area298m2 height6.7m; size/height convergence, northern candidate lower/flatter
  rejected; awaiting independent judge'
lon: -95.374484
lat: 35.965143
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003712.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003712.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003712
sculpt: sculpt.py
anchor:
  lon: -95.374484
  lat: 35.965143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007b7c8c03f9d757c0a8f45d5b89fb414015866d30f9d757c06633e25d89fb4140981f6e3df9d757c0af192a1087fb414046fcd4c2f6d757c0856c6aea86fb4140e7dc92c1f6d757c05011f12087fb41408e80c0b9f5d757c0d998d71187fb4140e86c01a1f5d757c077f4bf5c8bfb4140d5e4cef1f6d757c0d62a0b708bfb414022c731edf6d757c059c16f438cfb4140525f3bbdf7d757c07d3b2e4f8cfb41403a1d6dc1f7d757c053d625998bfb41402d8320f6f8d757c01e4d9aab8bfb41407b7c8c03f9d757c0a8f45d5b89fb4140
  bbox:
  - -95.374587
  - 35.965055
  - -95.374367
  - 35.965219
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held: nearest candidate dist21.8m
    score18.2 area298m2 height6.7m; size/height convergence, northern candidate lower/flatter
    rejected; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003712 — Parkinson, Amos, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Territorial Homes text+photos: two-story T-shaped weatherboard 40x40ft intersecting gable roof clipped north/south gables hipped front gable, circular corner porch conical roof columns weathervane, front pedimented porch ornamental gable, dormer/balcony above, tall 1/1 windows Greek Revival lintels, three-sided bay SW, rear gable+chimney. Photos viewed.

## Match decision

Chosen GERS `8ee93625-b213-46cc-9cfd-8411ddb03ab3` v4, score 18.2, dist 21.8 m,
area 298 m², sources Microsoft ML Buildings, evidence ['dist 21.8m'].
identity_held: nearest candidate dist21.8m score18.2 area298m2 height6.7m; size/height convergence, northern candidate lower/flatter rejected. Anchor = footprint ring vertex-mean (-95.374484, 35.965143), never the NRHP point
(-95.37423369799995, 35.96535542300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×12.2 m block at frame centre (0.65, -0.62), u at 0°,
   front S, roof cross, eave 6.0 m / total 9.0 m.
2. Openings: 4 front bays, 3 side bays, floors [0, 3.0], window (0.9, 1.9) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.25, 0.24, 0.23, 1] accent [0.88, 0.82, 0.7, 1],
   texture clapboard.

Gaps/inference: identity confidence medium-low; footprint larger than 40x40ft (porches/additions). Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held: nearest candidate dist21.8m score18.2 area298m2 height6.7m; size/height convergence, northern candidate lower/flatter reject") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003712 Parkinson, Amos, House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: nearest candidate dist21.8m score18.2 area298m2 height6.7m; size/height convergence, northern candidate lower/flatter rejected; awaiting independent judge'
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Territorial Homes text+photos: two-story T-shaped weatherboard 40x40ft intersecting gable roof clipped north/south gables hipped front gable, circular corner porch conical roof columns weathervane, front pedimented porch ornamental gable, dormer/balcony above, tall 1/1 windows Greek Revival lintels, three-sided bay SW, rear gable+chimney. Photos viewed. Model: 1. Massing: footprint-rooted 12.2×12.2 m block at frame centre (0.65, -0.62), u at 0°, front S, roof cross, eave 6.0 m / total 9.0 m. 2. Openings: 4 front bays, 3 side bays, floors [0, 3.0], window (0.9, 1.9) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as i Match: score 18.2, dist 21.8 m, area 298 m², sources Microsoft ML Buildings, evidence ['dist 21.8m']. identity_held: nearest candidate dist21.8m score18.2 area298m2 height6.7m; size/height convergence, northern candidate lower/flatter rejected. Anchor = footprint ring vertex-mean (-95.374484, 35.965143), n Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: nearest candidate dist21.8m score18.2 area298m2 height6.7m; size/height convergence, northern candidate lower/flatter rejected; awaiting independent judge'
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
