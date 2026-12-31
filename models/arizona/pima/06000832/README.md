---
nrhp_ref: 06000832
name: Ramada House
state: arizona
county: pima
city: Tucson
address: 2801 E Camino Norberto
gers_id: b64f971b-3991-4881-9ee3-f59b13c7bd4d
overture_version: 1
status: finished
held_reason: null
lon: -110.93109372
lat: 32.30739511
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000832
sculpt: sculpt.py
anchor:
  lon: -110.93109372
  lat: 32.30739511
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002a464c3f97bb5bc0482a9d595c274040d0f7ae9c98bb5bc067ed5b525a274040d61643de97bb5bc0eaa39de45827404029d082ab97bb5bc03efe1c305927404030c104c996bb5bc01557957d57274040c438245a97bb5bc0154328a556274040fb511e2796bb5bc0f3e846585427404037cfc76b94bb5bc080df75ec562740402a464c3f97bb5bc0482a9d595c274040
  bbox:
  - -110.9311897
  - 32.3072615
  - -110.9309339
  - 32.3075058
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000832 — Ramada House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1975 Judith Chafee Ramada House, 3,800 sq ft, white mortar-washed slump-block walls, flat wood-joist/composite-asphalt roof, three levels east-west, full-height bay windows, and defining enormous ramada: 26ft tall on south facade, formal 20ft grid, 20 round Douglas-fir poles, horizontal beams and closely-spaced 2x4 lattice shading most of house. Section 7 read; Photos PDF fetched, text-led.

## Match decision

Chosen GERS `b64f971b-3991-4881-9ee3-f59b13c7bd4d` v1, score 35.2, dist 34.8 m,
area 272.2 m², sources OpenStreetMap, Overture name None.
score 35.2, polygon-overlap 1.00, area 272.2m2, bbox 24x27m; margin over next candidate (0.8). Modelled house+ramada within footprint.
Anchor = footprint ring vertex-mean (-110.93109372, 32.30739511), never the NRHP point
(-110.93061609952088, 32.30717997074731).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 20×14 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.96, 0.95, 0.92, 1], roof [0.45, 0.38, 0.3, 1], accent [0.35, 0.25, 0.18, 1], texture stucco —
chosen to read as documented material, not generic tan. Heights eave 5.6 m /
total 8.0 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Judge reviews

# Judge review — 06000832 Ramada House (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: ramada is a flat lattice grid over the whole house, whereas the photos show a sloped ramada shading mainly the south facade on its 20-pole grid.
footprintProblem: none

Critique: Defining feature is captured: 20 poles (5x4 grid), beams and closely spaced lattice slats over a white flat-roofed, multi-level block, matching Section 7 and photos in spirit. Full-height bay windows are only partly expressed and the three east-west levels are simplified to two. Footprint polygon-overlap match is defensible (score 35.2) though the modelled house+ramada sit inside a 24x27 m bbox, hence fit 3 not higher. White slump-block and wood palette apt.

Regression/detail check: Pole/lattice rhythm is formal and regular as documented, no window-shard regression beyond renderer triangulation; detail check: no invented chimney, ramada slope is the silhouette miss.
