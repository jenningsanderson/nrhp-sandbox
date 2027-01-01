---
nrhp_ref: '80001937'
name: Saum Schools
state: minnesota
county: beltrami
city: Kelliher
address: Co. Hwy. 23
gers_id: a7e5de27-9435-4b1b-b366-475fa9e788ef
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.67605805
lat: 47.97638359
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001937.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001937.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001937
sculpt: sculpt.py
anchor:
  lon: -94.67605805
  lat: 47.97638359
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d0717f3f46ab57c07898f6cdfdfc47406b92697e46ab57c027367a90f9fc47400083eedc45ab57c0863eb37ff9fc47402a19a5f045ab57c06326512ff8fc4740decce84743ab57c08d49dae8f7fc4740f5f7ad3143ab57c02d0d5762f9fc4740e43098bf42ab57c009939856f9fc4740084f328342ab57c0498a236afdfc4740d0717f3f46ab57c07898f6cdfdfc4740
  bbox:
  - -94.6761776
  - 47.9763156
  - -94.6759346
  - 47.9764955
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001937 — Saum Schools

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1912 two-story frame Consolidated School, essentially rectangular with slight principal-facade entrance projection/vestibule, hipped roof, centrally positioned fanlighted dormer, basket-weave frieze band above double entry doors; photo shows white clapboard, tall grouped side windows both floors, front stair, roof vent/cupola. 1903 log school (second contributing building, north) is not in chosen footprint and not modelled.

## Match decision

Chosen GERS `a7e5de27-9435-4b1b-b366-475fa9e788ef` v1, score 21.2, dist 18.8 m,
area 299.4 m², margin 21.2 over next candidate, sources ['OpenStreetMap'],
evidence ['dist 18.8m']. Anchor = footprint ring vertex-mean
(-94.67605805, 47.97638359), never the NRHP point (-94.67597634299995, 47.97665516400008).
Identity confidence / flags: identity_held assumptive nearest (score<34); log school not in footprint; awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 7.0 m / total 9.6 m from nomination form and photo
proportion. Palette wall [0.92, 0.9, 0.84, 1], roof [0.45, 0.45, 0.47, 1], accent/trim [0.25, 0.28, 0.3, 1],
texture clapboard. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 80001937

Scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: entrance vestibule projection is far deeper than the slight projection documented, and 1903 log school (second contributing building) is omitted
footprintProblem: one-of-several

Section 7/photos: 1912 two-story white frame Consolidated School, essentially rectangular, slight principal-facade vestibule, hip roof, central fanlighted dormer, basket-weave frieze over double doors, grouped tall side windows; separate 1903 log school north. Model captures white clapboard, grouped side windows both floors, dormer/disc, frieze band, stair and roof vent/cupola, but vestibule block projects ~4.8m and dominates front, dormer sits over main roof edge rather than clearly central in slope. Identity assumptive nearest score 21.2/dist 18.8m, size/shape plausible but unverified; footprint contains only consolidated school. Regression/detail: windows regular/grouped correctly, cupola/vent silhouette present, no log building to judge.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
