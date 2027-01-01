---
nrhp_ref: '84003152'
name: Rock Front
state: oklahoma
county: mcintosh
city: Vernon
address: Broadway
gers_id: 652c4f2a-6420-4162-8b85-4ebd244df257
overture_version: 1
status: finished
held_reason: null
lon: -95.92640708
lat: 35.2141378
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003152
sculpt: sculpt.py
anchor:
  lon: -95.92640708
  lat: 35.2141378
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b121eea048fb57c0b8c8e2a36a9b41400ac3dbde49fb57c0760767a66a9b41409f82b2df49fb57c01df0afd4699b4140de93e23e4dfb57c0c4ec65db699b41409dd266414dfb57c0b4bbf6bb669b41409361cbe149fb57c00dbf40b5669b41403ac0dda348fb57c04e80bcb2669b414046e1c4a148fb57c05fb12bd2699b4140b121eea048fb57c0b8c8e2a36a9b4140
  bbox:
  - -95.9265903
  - 35.2140716
  - -95.9263079
  - 35.2141922
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 84003152 — Rock Front

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Rock Front / Vernon Post Office: single-story random-ashlar stone rectangular building, gabled roof, horizontal wood boards on west/east gables, attenuated rafters north/south, west front central panelled door flanked by fixed 3-light windows with stone lintels, no openings north/south, east rear two small 1/1 grilled windows + disused door, flagpole SW; photos show long stone side wall, pedimented stone front.

## Match decision

Chosen GERS `652c4f2a-6420-4162-8b85-4ebd244df257` v1, score 90.0, dist 0.0 m,
area 288.9 m², sources OpenStreetMap.
point-in-footprint score 90.0 area 288.9 m2; frame swapped so front is short west end, depth along long axis.
Anchor = footprint ring vertex-mean (-95.92640708, 35.2141378), never the NRHP point
(-95.92648849299997, 35.21408550000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.3×25.6 m block (centre offset 0.63,-3.82 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.6 m / total 5.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003152 Rock Front
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: random-ashlar stone texture and pedimented west front detail are flat; central door/flanking 3-light windows small on far end
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Single-story stone rectangle with gabled roof, blank north/south sides, rear small windows/door and flagpole matches Section 7/photos; point-in footprint score 90, front correctly at short west end.
Regression/detail check: Openings regular and correctly absent on long sides, flagpole present, no spurious dormers/chimney.
