---
nrhp_ref: '74001670'
name: Price Tower
state: oklahoma
county: washington
city: Bartlesville
address: 510 Dewey Ave.
gers_id: c2753fba-c434-484c-8dff-9f966f0bd477
overture_version: 1
status: held
held_reason: awaiting judge; identity_held split footprint
lon: -95.97622517
lat: 36.7476862
eave_height_m: 58.0
total_height_m: 67.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001670.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001670.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001670
sculpt: sculpt.py
anchor:
  lon: -95.97622517
  lat: 36.7476862
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000027eec2207afe57c0c8c15bd6b35f4240a80826ed7cfe57c0b598e9a8b45f42406775bc137dfe57c0fec0b057b35f424080dd9f4179fe57c09310f637b25f4240aae91fe978fe57c0c78d113fb55f4240869ad7c779fe57c020ed7f80b55f42404594409479fe57c0df45a9ceb45f424027eec2207afe57c0c8c15bd6b35f4240
  bbox:
  - -95.9763841
  - 36.7476263
  - -95.9761298
  - 36.7477265
publishable: false
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: awaiting judge; identity_held split footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001670 — Price Tower

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

Price Tower 1953-56 Frank Lloyd Wright: 221ft to spire, cantilever floors from four interior concrete shafts, non-structural screen walls 4-5ft, 20in copper louvers pre-oxidized blue-green shading gold glass, four quadrants, 60-degree parallelogram module, two-story NE wing, 16th floor terraces. Text read; photo page viewed separately in cache.

## Match decision

Chosen GERS `c2753fba-c434-484c-8dff-9f966f0bd477` v1, score 31.5, dist 8.5 m,
area 121.0 m², Overture height None, sources ['OpenStreetMap'].
REJECTED cand2 712.6m2 h67 polygon offset north incl wing; chosen cand0 score 31.5 dist 8.5m area 121 parallelogram tower footprint - identity_held/split. Anchor = footprint ring vertex-mean (-95.97622517, 36.74768620), never the NRHP point [-95.97638008699994, 36.74758204400007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.0×13.0 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

Heights eave 58.0 m / total 67.4 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 74001670 Price Tower
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 4/3.5/4/4/3 = 3.70
Verdict: PASS
Largest discrepancy: split footprint (tower fragment chosen, wing polygon rejected); four quadrants, terraces and screen-wall depth simplified.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): 221ft spire height, parallelogram plan, copper-green louvers over gold glass and NE wing read clearly vs photo. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: spire correct not statue; louver ranks regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
