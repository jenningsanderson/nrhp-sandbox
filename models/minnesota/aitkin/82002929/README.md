---
nrhp_ref: '82002929'
name: National Woodenware Company Superintendent's Residence
state: minnesota
county: aitkin
city: Hill City
address: SW Elm St. and Ione Ave.
gers_id: a9052fd1-a649-4af9-a59d-1dd4b214a945
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.59443068
lat: 46.99295293
eave_height_m: 5.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002929.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002929.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002929
sculpt: sculpt.py
anchor:
  lon: -93.59443068
  lat: 46.99295293
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009b54d91c0c6657c048348122167f474078561c180a6657c0d1e97937167f4740602b572e0a6657c070e93d3a1a7f4740e2efcd250b6657c076ee2c301a7f4740004e94290b6657c0b79503e21a7f47406be745370c6657c028db1bd71a7f47409b54d91c0c6657c048348122167f4740
  bbox:
  - -93.5944956
  - 46.992863
  - -93.5943661
  - 46.9930079
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002929 — National Woodenware Company Superintendent's Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1910 superintendent residence: rectangular 1.5-storey clapboard, gable roof/boxed cornice/gable returns, two interior brick chimneys, three pedimented dormers east + central dormer west, Tuscan pedimented portico/sunburst sheltering principal entrance offset west on north facade, elevated veranda Tuscan columns/turned balustrade east+south. Photo viewed (veranda, dormers).

## Match decision

chosen candidate idx0 score 90.0 dist 0.0m area 139.1m2 margin_vs_other 73.2 sources OpenStreetMap,Microsoft ML Buildings name=None; footprint 16.0x9.8m at 90deg. Anchor = footprint ring vertex-mean (-93.59443068, 46.99295293), never the NRHP point [-93.59447237199998, 46.99295998300005].
Identity: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.0×9.8 m on footprint axes (u at 90°, centre offset -1.93,0.01), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 5.0 m / total 8.4 m from nomination form and photo proportion.
Palette wall [0.88, 0.84, 0.74, 1] roof [0.42, 0.38, 0.34, 1] accent [0.6, 0.52, 0.4, 1] texture clapboard.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 82002929 (mn17j, independent judge, not sculptor)

Scores: 3.5/2.5/4/4/4 = 3.60
Verdict: HELD
Largest discrepancy: several windows sit on bbox segments outside the inset walls (rear/side facades), floating off the clapboard
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
1.5-storey gable-roofed clapboard residence with elevated veranda (columns, rail, deck) on east+south, three pedimented dormers on one slope plus central dormer opposite, two interior brick chimneys, Tuscan portico with pyramid cap at the offset north entrance and steps - all documented features present and the render reads well. Opening placement is the defect: front-face windows land on the wall, rear/side ones float. Gable returns/boxed cornice/sunburst simplified away. Footprint score 90 dist 0 fits.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
