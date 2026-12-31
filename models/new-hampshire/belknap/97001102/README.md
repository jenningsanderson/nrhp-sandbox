---
nrhp_ref: 97001102
name: Mooney, Washington, House
state: new-hampshire
county: belknap
city: New Hampton
address: Jct. of NH 104 and I-93
gers_id: 32346633-54cf-461a-a647-dab4301d4a52
overture_version: 4
status: finished
held_reason: null
lon: -71.64106116666666
lat: 43.614483
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001102.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001102.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001102
sculpt: sculpt.py
anchor:
  lon: -71.64106116666666
  lat: 43.614483
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000002b9c49107e951c07592ad2ea7ce45402575029a08e951c0b64df1b8a8ce45402b323a2009e951c0fd2d01f8a7ce4540382ee3a606e951c0d6027b4ca4ce4540042159c004e951c093ab58fca6ce4540ebaa402d06e951c07a1b9b1da9ce454002b9c49107e951c07592ad2ea7ce4540
  bbox:
  - -71.641182
  - 43.614389
  - -71.640915
  - 43.614536
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c2da68ff-235b-4664-9f42-52e2b6b5d0d5
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001102 — Mooney, Washington, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF)

Vernacular Federal house: 2.5-storey gable central-chimney main block facing SE to Route 104, 5-bay symmetrical front paired windows, 9/6 sash, central entry pilasters/sidelights/projecting cornice, granite step; gable ends 2x 9/6 each floor + 2x 6/6 in gable, side entry SW; massive plain brick centre chimney, cedar shake roof (modelled brown-grey), clapboard, brick foundation; 1-storey gabled ell perpendicular at rear west end with narrow SW addition and deck. Text read; photo render incomplete.

## Match decision

confident: top score 35.3 dist 4.7m margin over 0, 157.6m2 L-outline main u[-5.5,7.6] v[-9.2,1] + ell u[-5.6,-2] v[1,8.2]. Chosen GERS `32346633-54cf-461a-a647-dab4301d4a52` v4, score 35.3,
dist 4.7 m, area 157.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.64106116666666, 43.614483), never the NRHP point
(-71.64094396399997, 43.614553381000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower per nomination (u at 44°).
2. Openings/features: doors, sash/louver rhythm per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/steps, shutters/dormers as documented.

White clapboard, dark roof, dark glazing/shutters. Heights eave 5.6 m /
total 8.8 m from nomination form and photo proportion. Unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 97001102 Mooney, Washington, House
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Pair front windows more explicitly and add entry pilasters/sidelights and ell deck/addition.
footprintProblem: none
2.5-story central-chimney gable house with rear ell matches L footprint and Section 7.
Five-bay front, gable-end pairs and rear windows are regular; photo render incomplete.
Massive center chimney, entry cornice and steps present; cedar-shake roof color plausible.
Confident candidate with margin; footprint 4.
