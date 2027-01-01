---
nrhp_ref: '84003134'
name: Stroud, James W., House
state: oklahoma
county: lincoln
city: Stroud
address: 110 E. 2nd St.
gers_id: 8aaea848-fde9-40b8-8330-93f8def052f3
overture_version: 4
status: finished
held_reason: null
lon: -96.65338979
lat: 35.74770282
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003134
sculpt: sculpt.py
anchor:
  lon: -96.65338979
  lat: 35.74770282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ca6fd1c9d22958c03166a60fb8df414082c06fe8d22958c0c1d0d9b8b4df4140ad736781d12958c080e14b97b4df4140fa83dca0d12958c07c5e961bb1df414089a02067d02958c0222d3afeb0df414001d41e40d02958c080c7a64bb5df414072a609dbcf2958c01a8c6c42b5df4140bf7163c4cf2958c0310a82c7b7df4140ca6fd1c9d22958c03166a60fb8df4140
  bbox:
  - -96.6534978
  - 35.7475889
  - -96.6533061
  - 35.7478046
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003134 — Stroud, James W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1898 two-story clapboard J.W. Stroud House 24x36ft orig, steep hip roof with deck, intersecting gables N/W/E, two-story three-sided projecting bay facade pedimented entry, diagonal brackets, stained glass square in cross gable, cornice-head windows (photo).

## Match decision

Chosen GERS `8aaea848-fde9-40b8-8330-93f8def052f3` v4. score 38.5 dist 1.5m. Overture height 5.18450927734375.
Anchor = footprint ring vertex-mean (-96.65338979, 35.74770282), never the NRHP point
(-96.65329620199998, 35.747807085000034).
Frame u at 0.0deg, model rect u -9.76..7.56 v -12.59..11.25, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, hip roof, eave 6.6 m / total 10.0 m.
2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.84, 0.78, 0.66, 1] ROOF [0.38, 0.35, 0.32, 1] ACCENT [0.34, 0.4, 0.44, 1] texture clapboard.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003134 Stroud, James W., House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1898 two-story clapboard J.W. Stroud House 24x36ft orig, steep hip roof with deck, intersecting gables N/W/E, two-story three-sided projecting bay facade pedimented entry, diagonal brackets, stained glass square in cross gable, cornice-head windows (photo). Model: 1. Massing: footprint-rooted block, hip roof, eave 6.6 m / total 10.0 m. 2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.84, 0.78, 0.66, 1] ROOF [0.38, 0.35, 0.32,  Match: Chosen GERS `8aaea848-fde9-40b8-8330-93f8def052f3` v4. score 38.5 dist 1.5m. Overture height 5.18450927734375. Anchor = footprint ring vertex-mean (-96.65338979, 35.74770282), never the NRHP point (-96.65329620199998, 35.747807085000034). Frame u at 0.0deg, model rect u -9.76..7.56 v -12.59..11.25,  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (22 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
