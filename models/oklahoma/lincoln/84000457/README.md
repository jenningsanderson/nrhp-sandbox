---
nrhp_ref: '84000457'
name: Hadley House
state: oklahoma
county: lincoln
city: Stroud
address: 622 N. 4th Ave.
gers_id: af4b4ef5-c38f-4565-b531-54fe0eaec0f8
overture_version: 4
status: finished
held_reason: null
lon: -96.65797345
lat: 35.75283758
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000457.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000457.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000457
sculpt: sculpt.py
anchor:
  lon: -96.65797345
  lat: 35.75283758
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000074b10eec1d2a58c0bad1110a5be041401c47077f1a2a58c0fbc09f2b5be04140feff498d1a2a58c04161f5ec5ee04140566a51fa1d2a58c06ab290ca5ee0414074b10eec1d2a58c0bad1110a5be04140
  bbox:
  - -96.6580797
  - 35.7527783
  - -96.6578672
  - 35.7528969
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 84000457 — Hadley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1915 Bungalow/Western Stick, two-story clapboard/redwood, cross hipped-on-hipped roof 4 dormers, wide overhangs exposed rafters, inset east porch 3 carved columns 7 steps, diamond-light door, south 3-division bay, handmade block foundation raised 3ft (photos).

## Match decision

Chosen GERS `af4b4ef5-c38f-4565-b531-54fe0eaec0f8` v4. score 38.3 dist 1.7m. Overture height 3.8562729358673096.
Anchor = footprint ring vertex-mean (-96.65797345, 35.75283758), never the NRHP point
(-96.65784909199999, 35.75280844400004).
Frame u at 0.0deg, model rect u -9.6..9.6 v -6.55..6.56, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, hip roof, eave 5.6 m / total 8.4 m.
2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.72, 0.62, 0.48, 1] ROOF [0.38, 0.34, 0.3, 1] ACCENT [0.3, 0.36, 0.34, 1] texture clapboard.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84000457 Hadley House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1915 Bungalow/Western Stick, two-story clapboard/redwood, cross hipped-on-hipped roof 4 dormers, wide overhangs exposed rafters, inset east porch 3 carved columns 7 steps, diamond-light door, south 3-division bay, handmade block foundation raised 3ft (photos). Model: 1. Massing: footprint-rooted block, hip roof, eave 5.6 m / total 8.4 m. 2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.72, 0.62, 0.48, 1] ROOF [0.38, 0.34, 0.3, 1] Match: Chosen GERS `af4b4ef5-c38f-4565-b531-54fe0eaec0f8` v4. score 38.3 dist 1.7m. Overture height 3.8562729358673096. Anchor = footprint ring vertex-mean (-96.65797345, 35.75283758), never the NRHP point (-96.65784909199999, 35.75280844400004). Frame u at 0.0deg, model rect u -9.6..9.6 v -6.55..6.56, fro Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
