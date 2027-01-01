---
nrhp_ref: '86003599'
name: Nelson and Albin Cooperative Mercantile Association Store
state: minnesota
county: watonwan
city: LaSalle
address: Co. Hwy. 6
gers_id: 5df40a0b-088f-4873-8234-d73a62e7c127
gers_ids:
- 5df40a0b-088f-4873-8234-d73a62e7c127
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; 1896 addition merged; warehouse unmodelled
lon: -94.63976933
lat: 44.10868925
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003599
sculpt: sculpt.py
anchor:
  lon: -94.63976933
  lat: 44.10868925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000324b4c61efa857c060e811a3e70d46408560b076efa857c06a28ffa4eb0d4640a752fd94f4a857c0e144f46beb0d464089dd2d7ff4a857c0d704076ae70d4640324b4c61efa857c060e811a3e70d4640
  bbox:
  - -94.6399281
  - 44.1086247
  - -94.6396106
  - 44.1087538
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; 1896 addition merged; warehouse unmodelled
  sculptor_agent: f4d63f2a-eea4-493c-8fe5-2e360e4a614f
  judge_agent: 7690414c-0d8b-467c-9ab7-2d4ad208e22a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003599 — Nelson and Albin Cooperative Mercantile Association Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1894 two-story gable-roofed woodframe clapboard store (Godahl), east main facade: recessed central entrance, large display windows under leaded-glass transoms, two 2nd-story 2/2 windows, false front with bracketed cornice + simple pediment + flagpole; 1896 L-shaped north/rear addition with east display window/transom; side/rear 2/2 windows and single doors; wood-shingle roof. Separate 1895 warehouse west is second contributing building, not in chosen footprint. Photo looking east/southwest viewed.

## Match decision

Chosen GERS score 90.0 point-in-footprint, dist 0.0m, area 340.0m2, margin 73.3. Footprint 25.0x13.5m rectangle includes 1896 addition merged with main store; warehouse candidate west not modelled (flagged).
Anchor = footprint ring vertex-mean (-94.63976933, 44.10868925), never the NRHP point [-94.63975947299997, 44.10869056100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.4x14.3 m frame (u at 0°), roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/canopy/steps, dormers/gablets as documented; lettering/signage text not modelled.

Heights eave 7.0 m / total 10.2 m from story count, nomination dimensions and photo proportion.
Palette wall [0.88, 0.86, 0.8, 1] roof [0.42, 0.36, 0.3, 1] accent [0.3, 0.28, 0.26, 1] texture wood, from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86003599 Nelson and Albin Cooperative Mercantile Association Store

Independent critical judge (separate from sculptor). Compared candidate/stage renders and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn10. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3.0/3.0/3.5/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: 1896 L-shaped north/rear addition is flattened into one long gabled rectangle and the contributing 1895 warehouse west is not modelled
footprintProblem: one-of-several

Massing/roof: two-story gable-roofed store with east false front, pediment and flagpole matches photos; the merged rectangle gives no L-shaped addition massing or lower addition roofline. Openings/bays: east recessed entrance, two display windows and two second-story windows are right, but five two-story windows per long side is an over-regular invented rhythm against the sparse side/rear 2/2 windows in text/photos. Features: bracketed cornice, transom band, steps and chimney present; leaded-glass transoms only suggested by a band. Materials/color: white clapboard/wood and brown shingle roof correct. Footprint fit: point-in-footprint for the store, but it merges main store + addition and omits the second contributing building.

Regression/detail check: Stage-3 pediment/brackets/flagpole are documented silhouette details and window regularity is preserved — indeed too regular on the sides; no signage lettering invented.
