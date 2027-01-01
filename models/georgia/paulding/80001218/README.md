---
nrhp_ref: '80001218'
name: Paulding County Courthouse
state: georgia
county: paulding
city: Dallas
address: Courthouse Sq.
gers_id: fc68e978-1694-421c-9747-63ae5764b88e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.8413674
lat: 33.9240334
eave_height_m: 9.2
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001218
sculpt: sculpt.py
anchor:
  lon: -84.8413674
  lat: 33.9240334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000022000000d9243fe2d73555c080947dfc4af640403e2fcb8dd83555c0196140e54ef640400ebf9b6ed93555c0d8158e7b4ef64040fc98c57ad93555c0aef204c24ef64040fbeeb14fdb3555c031618fe44df64040efb6c13fdb3555c014909b864df64040efb32506dc3555c08b7e7e294df6404054f2fb48db3555c02ee411dc48f64040ae26f49fda3555c069fcc22b49f64040de938785da3555c0db89929048f640406caa93d8da3555c0885d256948f640403d29931ada3555c01986d91544f64040550ca194da3555c0fbe2f7db43f64040f5a7435dda3555c025c4019942f640406ddb4136da3555c00236d6b441f6404020e57162d93555c0c603801942f6404079baa937d93555c0fc5ef9e241f64040735996f9d83555c091f0bdbf41f640403858eebbd83555c0492a53cc41f64040e5147882d83555c0af939ff941f6404062646e63d83555c0c02ca34742f64040f63a4e76d83555c03d34e2b842f640405cec5113d83555c0a29d2ee642f640409835b1c0d73555c0f6c99b0d43f64040689a0bb7d73555c096653ed642f6404039a6dd9ed63555c007639f5b43f64040390202e7d63555c06693b2fb44f64040e5d594bfd63555c0c5c9fd0e45f6404068b4b002d73555c08907399446f6404003626de7d63555c04141cea046f64040c72f174cd73555c0649bafed48f640408c457820d73555c0ed50a80249f640403ed6427fd73555c00f7d772b4bf64040d9243fe2d73555c080947dfc4af64040
  bbox:
  - -84.8415542
  - 33.9238802
  - -84.8412244
  - 33.9242827
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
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

# 80001218 — Paulding County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 candidate; independent j-ga10 judged stage-3, same-agent re-judge 3.0 HELD (not independent); awaiting independent re-judge. See JUDGE.md.

## Evidence

1890s Queen Anne courthouse (Bruce & Morgan), rectangular, asymmetrical massing, rough stone foundation at varying heights, huge round-arch entry, pyramidally capped clock tower in five stages (open belfry third stage, four clocks fourth) at southwest corner per nomination, picturesque octagonal capped tower opposite entrance with foliate/geometric terra-cotta panels, terra-cotta banding enriching brick/stone, round/square/rectangular/segmentally arched windows of varying sizes, hipped roof. TEXT-ONLY: Photos PDF is 1-page not-digitized placeholder; Mapillary panorama search returned 0. Tower placement follows footprint: separate 41.8 m2 / 15 m-high footprint overlaps SE corner of main footprint, modelled as clock tower there - orientation vs nomination SW flagged.

## Match decision

Chosen GERS `fc68e978-1694-421c-9747-63ae5764b88e` v3, score 39.7, dist 0.3 m,
area 835.4 m², sources OpenStreetMap. score 39.7 (>=34), dist 0.3 m, name Dallas City Hall (historic courthouse reuse), margin 8.9 over overlapping tower footprint; main footprint 835.4 m2 asymmetrical rectangle.
Anchor = footprint ring vertex-mean (-84.8413674, 33.9240334), never the NRHP point
(-84.84125218199995, 33.92407016000004). Identity confidence: high (tower orientation flagged).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -74°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 9.2 m / total 19.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.54, 0.32, 0.24, 1], ROOF [0.34, 0.33, 0.34, 1],
ACCENT [0.8, 0.72, 0.58, 1], texture brick. Gaps/inference flagged in evidence
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama searches (250 m) returned 0 for the text-only/ambiguous sites checked
and were not used — NPS text/photos were the evidence (text-only where the
Photos PDF is a not-digitized placeholder, noted above).

## Stage 5 fix (f-ga10, local only)

Judge j-ga10 largest discrepancy addressed: fixed coordinate-swapped end segments (floating windows now seated on end walls), stone foundation band, belfry arches on all tower faces, darker brick (text-only). Saved `rounds/stage-5.gltf` (= candidate). Same-agent re-judge (not independent): 3/3/3/3/3 = 3.0, HELD. Remaining largest discrepancy: tower placement SE vs nomination SW unresolved; five-stage tower simplified. footprintProblem: none. See JUDGE.md.

## Judge reviews

# Judge — 80001218 Paulding County Courthouse

Independent judge j-ga10 (separate from sculptor), local only. Evidence: nomination
Section 7 text and Photos from cache-ga10 (text-only where the Photos PDF is a
not-digitized placeholder, noted in critique); candidate.gltf rendered with
pipeline/render_gltf_png.py plus a reverse-azimuth render, compared against evidence.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3/2/3/2/3 = 2.6
Verdict: HELD
Largest discrepancy: window elements float detached off the building in both render views and openings are sparse against the documented varied round/square/segmental windows
footprintProblem: none

Text-only evidence (Photos PDF not digitized). Hipped roof, clock tower with clock faces, secondary capped tower and terra-cotta-toned banding gestures follow Section 7, and main footprint identity is high-confidence. But detached floating windows are a geometry defect, the five-stage tower/open belfry and huge round-arch entry do not read, stone foundation variation is absent, and brick renders tan. Tower placement follows the overlapping footprint at the SE corner against the nomination's SW description — flagged, not resolved. Regression/detail: clock faces present (not a spire/statue confusion), but floating openings and sparse bays fail the detail pass.

## Stage-5 re-judge — f-ga10 (same agent as fixer, NOT independent)

Fix applied: fixed coordinate-swapped end segments (floating windows now seated on end walls), stone foundation band, belfry arches on all tower faces, darker brick (text-only). Rendered candidate.gltf (= rounds/stage-5.gltf) with pipeline/render_gltf_png.py and compared against cache-ga10 evidence / prior j-ga10 critique. Regression/detail: no new floating elements seen in render; regular windows stay regular.

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: tower placement SE vs nomination SW unresolved; five-stage tower simplified
footprintProblem: none

## Independent re-judge — rj-ga10 (separate from sculptor and fixer, local only)

Evidence: cache-ga10 nomination Section 7 text + Photos (text-only where Photos PDF is not-digitized placeholder, noted below); candidate.gltf verified identical to rounds/stage-5.gltf, rendered with pipeline/render_gltf_png.py plus reverse-azimuth render, compared vs evidence and rounds/stage-3.gltf for regression. Rubric: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean >= 3.5, none < 3, footprint >= 3.

Final scores: 3/3/3/2/3 = 2.8
Verdict: HELD
Largest discrepancy: five-stage tower/open belfry and huge round-arch entry do not read; tower placement SE vs nomination SW unresolved (text-only)
footprintProblem: none

Text-only (Photos PDF not digitized). Hipped roof, clock faces (not spire/statue), secondary capped tower and stone foundation band follow Section 7; stage-5 seated stage-3 floating windows on end walls and added belfry arches. Brick tan, openings sparse/X-braced, tower small against roof mass. Regression/detail: no floating elements now, windows regular; identity high-confidence but tower position flagged.
