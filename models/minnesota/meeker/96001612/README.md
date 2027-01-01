---
nrhp_ref: '96001612'
name: District No. 48 School
state: minnesota
county: meeker
city: Dassel
address: off Co. Hwy. 6, approximately 1 mi. S of US 12, Collinwood Township
gers_id: af21b85d-ee2f-4e69-9071-7484780e06be
overture_version: 4
status: finished
held_reason: null
lon: -94.261040875
lat: 45.064983225
eave_height_m: 3.9
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001612.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001612.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001612
sculpt: sculpt.py
anchor:
  lon: -94.261040875
  lat: 45.064983225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c2323674b39057c0ff9c386f528846403e1a9826b69057c02fab0bd35288464002a32655b69057c0adeccc4e50884640511b30a3b39057c0e91e23ea4f884640c2323674b39057c0ff9c386f52884640
  bbox:
  - -94.2611287
  - 45.0649388
  - -94.260953
  - 45.0650276
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 96001612 — District No. 48 School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Greek Revival one-room school c.1870, wood weatherboard, brick foundation, front gable with round vent, central front door flanked by tall windows, side windows (3+ door on photographed side), small belfry with arched openings and pyramidal/asphalt roof at front ridge, brick chimney rear slope, entry steps/ramp. Photo viewed; continuation text sparse in OCR.

## Match decision

Candidate score40 dist0 area112m2, margin40; 13.8x9.8m outline fits one-room school. Identity confident.
Chosen GERS `af21b85d-ee2f-4e69-9071-7484780e06be` v4, score 40.0, dist 0.0 m, area 111.8 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.261040875, 45.064983225), never the NRHP point [-94.26104883699998, 45.06494477900003].
Frame 8.55×13.02 m at 84.2°, front at +v, centre offset (-0.0, -0.0).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 3.9 m / total 7.2 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.92, 0.9, 0.84, 1], roof [0.25, 0.24, 0.23, 1], accent [0.4, 0.3, 0.22, 1], texture wood.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 96001612 District No. 48 School

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: belfry is slightly tall/heavy for the roof and the photographed side door is missing
footprintProblem: none

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: Greek Revival one-room weatherboard school, front gable with round vent, central door flanked by tall windows, side windows, small arched belfry with pyramidal roof, rear-slope brick chimney. Model matches all of these, white wood palette and footprint size fit well. Belfry rises above stated total height and side elevation lacks the extra door seen in photo.

Regression/detail check: Windows regular and documented; silhouette belfry (not spire) and chimney correctly placed. No over-complication.
