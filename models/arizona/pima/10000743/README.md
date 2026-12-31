---
nrhp_ref: '10000743'
name: Haynes Building
state: arizona
county: pima
city: Tucson
address: 312-314 E. Sixth St
gers_id: 14c477bb-3d51-41da-a1af-242763001f64
overture_version: 2
status: finished
held_reason: null
lon: -110.96673995
lat: 32.2292776
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000743
sculpt: sculpt.py
anchor:
  lon: -110.96673995
  lat: 32.2292776
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000059a65f22debd5bc0d7e484645c1d40409fc2b6eadfbd5bc0006432665c1d40402861a6eddfbd5bc0f286ea9c551d40407632384adebd5bc05d990178551d404059a65f22debd5bc0d7e484645c1d4040
  bbox:
  - -110.9667925
  - 32.2291708
  - -110.966683
  - 32.2293823
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000743 — Haynes Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Haynes Building 1928 Joesler styled commercial block, rectangular plan filling lot, stuccoed masonry front (north), three segmental arches on pilasters with storefront windows/tile bases/recessed entrances, tiny circular ceramic-tile windows centred above arches, central tower Mission-tile roof with arched doorway + sculptural balcony wrought-iron railing, west parapet, east tile shed roof, brick-faced block side/rear/cornice band. Section 7 read; Photos stub, text-only.

## Match decision

Chosen GERS `14c477bb-3d51-41da-a1af-242763001f64` v2, score 90.0, dist 0.0 m,
area 227.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, area 227.5m2; 247m2 neighbour 4.8m east rejected (point inside chosen, frontage/depth fits lot), margin 54.8.
Second candidate: score 35.2, dist 4.8 m, area 247.4 m², GERS 19462882-d700-408c-899b-c92795e3169e.
Anchor = footprint ring vertex-mean (-110.96673995, 32.22927760), never the NRHP point
(-110.96668475899997, 32.22936350200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, modelled 10×23 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

Palette WALL [0.9, 0.84, 0.72, 1], ROOF [0.62, 0.32, 0.2, 1], ACCENT [0.13, 0.17, 0.19, 1], texture stucco — from documented
materials in Evidence. Heights eave 4.6 m / total 7.4 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 10000743 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: principal north facade not shown in render viewpoint; side/rear windows are inferred regular rhythm
footprintProblem: none

Critique: Rectangular lot-filling block, three segmental arches, disc ceramic-tile windows above arches, central tower with arched doorway, balcony/rail, west parapet, east tile shed and brick cornice band are coded from Section 7. Point-in-footprint, neighbour rejected with margin.

Regression/detail check: Arch/disc rhythm regular and documented; no signage invented. Tower is a documented tower, not spire/statue confusion.
