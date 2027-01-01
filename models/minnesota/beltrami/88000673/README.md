---
nrhp_ref: '88000673'
name: Great Northern Depot
state: minnesota
county: beltrami
city: Bemidji
address: Minnesota Ave.
gers_id: f12c2773-5f88-46d2-be99-6f7a634dbf00
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.8824701
lat: 47.46755723
eave_height_m: 4.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000673
sculpt: sculpt.py
anchor:
  lon: -94.8824701
  lat: 47.46755723
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007719598d80b857c05816f142dfbb4740471c57c881b857c0effbdc75dbbb47405f025c3574b857c00b1a44b5d2bb47408afa6e0473b857c009980a3bd6bb47407719598d80b857c05816f142dfbb4740
  bbox:
  - -94.8829213
  - 47.4673678
  - -94.8820201
  - 47.4677509
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000673 — Great Northern Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

One-story cruciform depot: hip-roofed rectangular block 33x217 ft intersected near west end by cross-gabled pavilion 20x48 ft; red-brown brick, buff sandstone trim/water table/stringcourse, green composition shingles, green-and-white doors, green sash, wide overhanging eaves on exposed rafters, oversized freight doors with Roman-arched fanlights and stone keystones both facades, pavilion semicircular fanlight over projecting bay window, personnel doors with transoms.

## Match decision

Chosen GERS `f12c2773-5f88-46d2-be99-6f7a634dbf00` v2, score 34.3, dist 5.7 m,
area 942.7 m², margin 34.0 over next candidate, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 5.7m']. Anchor = footprint ring vertex-mean
(-94.88247010, 47.46755723), never the NRHP point (-94.88242304699997, 47.467667035000034).
Identity confidence / flags: awaiting judge; footprint wider than 33ft block (platform merged), modelled narrower.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -25°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 4.4 m / total 6.9 m from nomination form and photo
proportion. Palette wall [0.48, 0.26, 0.2, 1], roof [0.22, 0.38, 0.3, 1], accent/trim [0.82, 0.74, 0.58, 1],
texture brick. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 88000673

Scores: 4/3/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Overture footprint (942.7 m2) is much wider/larger than documented 33x217ft block plus 20x48ft pavilion, apparently including platform/dock
footprintProblem: too-big

Section 7/photos: cruciform one-story depot, hip-roof 33x217ft block, cross-gabled 20x48ft pavilion near west end, red-brown brick, buff sandstone water table/stringcourse, green shingles/sash, wide eaves/rafters, oversized Roman-arched freight doors with fanlights/keystones both facades, pavilion fanlight over projecting bay. Model dimensions correctly use ~66x10m block and ~6.5x14.6m pavilion, green roof, bands, brackets, bay and arched doors, so building massing is right but it does not fill footprint polygon; footprint fit therefore low despite correct identity (score 34.3/5.7m). Freight doors read small/regular rather than oversized irregular row. Regression/detail: chimney added without clear photo evidence in viewed elevation; signage absent correctly, pavilion fanlight/bay present.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
