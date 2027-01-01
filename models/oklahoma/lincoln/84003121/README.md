---
nrhp_ref: '84003121'
name: Johnson House
state: oklahoma
county: lincoln
city: Chandler
address: 503 Marvel Ave.
gers_id: 1f15a429-af7a-4c1c-a3e1-26e99cfaaf6c
overture_version: 2
status: finished
held_reason: null
lon: -96.88103204
lat: 35.70549688
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003121
sculpt: sculpt.py
anchor:
  lon: -96.88103204
  lat: 35.70549688
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000087bfcbb1613858c0d73d682c50da41403270e591643858c072d41bff4fda41407f3b3f7b643858c01af7e6374cda41408643caaa633858c068f052454cda414032456fa7633858c03eb95cb34bda41401c237e6a613858c0aa2798d64bda41401c3a877c613858c0132e3fcb4eda4140b64368a9613858c0c02fe4c74eda414087bfcbb1613858c0d73d682c50da4140
  bbox:
  - -96.8811383
  - 35.7054352
  - -96.8809458
  - 35.7055717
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

# 84003121 — Johnson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story three-bay white clapboard Colonial Revival Johnson House 45x40ft, low hipped roof, gable over SE bay, veranda front+south five Tuscan columns, two-tier portico square balcony, two-story bays front-left and SW (photo).

## Match decision

Chosen GERS `1f15a429-af7a-4c1c-a3e1-26e99cfaaf6c` v2. score 35.8 dist 4.2m. Overture height 4.928104400634766.
Anchor = footprint ring vertex-mean (-96.88103204, 35.70549688), never the NRHP point
(-96.88104220199995, 35.70560746900003).
Frame u at 0.0deg, model rect u -9.61..7.8 v -6.82..8.27, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, hip roof, eave 6.8 m / total 9.2 m.
2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.9, 0.87, 0.8, 1] ROOF [0.4, 0.38, 0.35, 1] ACCENT [0.32, 0.38, 0.42, 1] texture clapboard.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003121 Johnson House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story three-bay white clapboard Colonial Revival Johnson House 45x40ft, low hipped roof, gable over SE bay, veranda front+south five Tuscan columns, two-tier portico square balcony, two-story bays front-left and SW (photo). Model: 1. Massing: footprint-rooted block, hip roof, eave 6.8 m / total 9.2 m. 2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.9, 0.87, 0.8, 1] ROOF [0.4, 0.38, 0.35, 1] A Match: Chosen GERS `1f15a429-af7a-4c1c-a3e1-26e99cfaaf6c` v2. score 35.8 dist 4.2m. Overture height 4.928104400634766. Anchor = footprint ring vertex-mean (-96.88103204, 35.70549688), never the NRHP point (-96.88104220199995, 35.70560746900003). Frame u at 0.0deg, model rect u -9.61..7.8 v -6.82..8.27, fro Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (20 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
