---
nrhp_ref: '74000450'
name: Superintendent's Residence
state: arizona
county: coconino
city: Grand Canyon
address: Off Rte. 8A, in Grand Canyon National Park
gers_id: 3ac0f44f-deda-4c4d-bcc8-49310ae23307
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.13542622
lat: 36.05693835
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000450.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000450.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000450
sculpt: sculpt.py
anchor:
  lon: -112.13542622
  lat: 36.05693835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000745e6397a8085cc03916ca784a0742402d98f8a3a8085cc0f14927124c07424074fc06dca9085cc0d9d946f24b07424074fc06dca9085cc0922d814a4b0742408a0453cdac085cc0e09cb6eb4a07424066a19dd3ac085cc044be4ba94b074240f56ff2b6ad085cc02d4e6b894b07424072d6f1a9ad085cc0457cccac4a074240126ff838ae085cc04b81bba24a0742400c3cf71eae085cc0ed2296de480742408a0453cdac085cc0ed2296de480742400d9e53daac085cc05eca0a8f47074240bb359f29aa085cc06a300dc347074240fcc80803aa085cc0c467a153460742406e2b627da8085cc0ee42739d46074240d394aeaaa8085cc058079b95480742406f5c10dba7085cc0dbb7a4b4480742402796a5e7a7085cc01ba1fa624a074240745e6397a8085cc03916ca784a074240
  bbox:
  - -112.1356337
  - 36.0568337
  - -112.1352451
  - 36.057009
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000450 — Superintendent's Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Superintendent's Residence: originally small L-shaped two-story, stone bottom floor, wood upper, 1931 enlarged in NPS/Swiss-chalet style, cross-gabled masses, porch/enclosed entrance to living room, stone fireplaces, garage in lower level. Text+photo viewed. Nearest 1025m2 candidate rejected for exact-name 408m2 footprint.

## Match decision

Chosen GERS `3ac0f44f-deda-4c4d-bcc8-49310ae23307` v1, score 25.0, dist 82.1 m,
area 407.8 m², name "Superintendent's Residence", sources ['OpenStreetMap'],
evidence ["name-sim 1.00 'Superintendent's Residence'"]. identity by exact name convergence despite 82.1m point offset; identity_held.
Anchor = footprint ring vertex-mean (-112.13542622, 36.05693835), never the NRHP point [-112.13544901999995, 36.05609311500007].
Modelled rect 24.7×13.9 m on footprint PCA axes (u at -5.0°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 6, sides 4, floors [(0.8, 2.4), (3.6, 5.2)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.35, 0.26, 0.18, 1] / roof [0.32, 0.28, 0.24, 1] / accent [0.6, 0.55, 0.48, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 5.6 m / total 8.4 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

stone lower storey full-height (0-2.7m) banded on each mass with lower windows redrawn over it (was detached triangular perimeter band hiding openings); porch attached with stone piers; chimneys trim. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 74000450 Superintendent's Residence (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: stone lower floor renders as triangular-patterned band and openings are mostly hidden/irregular diamond shapes
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Exact-name footprint chosen over nearer oversize candidate is defensible (82.1m point offset, identity_held). Cross-gabled NPS/Swiss-chalet mass and stone chimneys present, but porch/enclosed entrance, stone piers/fireplaces and wood-upper/stone-lower distinction do not read cleanly.

## Regression / detail check
Window regularity poor (slivers/diamonds at stone band); chimneys evidenced; no dormers/signage invented; lower band geometry looks detached/wrapped.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: openings render as triangular shards/slots and stone-lower/wood-upper distinction is only a light band; identity_held by exact name despite 82.1m offset
footprintProblem: none

### Critique
Stage-5 made stone lower storey full-height banded on each mass, redrew lower windows over it, attached porch with stone piers. Cross-gabled NPS/Swiss-chalet mass and stone chimneys present both views, but upper windows sparse, lower openings irregular diamond/triangle shards, enclosed entrance/fireplaces/garage not legible. Palette wood/stone documented.

### Regression / detail check
Detached triangular perimeter band fixed vs stage-3, but window-shard irregularity remains a regression-class detail defect. Chimneys evidenced; no invented dormers/signage.
