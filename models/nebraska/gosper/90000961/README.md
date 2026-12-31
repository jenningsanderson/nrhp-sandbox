---
nrhp_ref: '90000961'
name: Gosper County Courthouse
state: nebraska
county: gosper
city: Elwood
address: 507 Smith Ave.
gers_id: 737d5e4a-cd98-445e-9a06-b671e86f55c5
overture_version: 1
status: finished
held_reason: null
lon: -99.8609602
lat: 40.58782002
eave_height_m: 8.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000961.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000961.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000961
sculpt: sculpt.py
anchor:
  lon: -99.8609602
  lat: 40.58782002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005f6d7b7118f758c05bc3561a424b444033cb54771bf758c0977fe321424b4440cea623801bf758c0ef2bc544394b4440f9484a7a18f758c0482f0f3e394b44405f6d7b7118f758c05bc3561a424b4440
  bbox:
  - -99.8610535
  - 40.5876844
  - -99.8608669
  - 40.5879557
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 8d0351b1-88cb-4996-bd97-b90852c20b3d
  judge_agent: 507271b7-0480-4023-9784-72c1aa896311
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000961 — Gosper County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1939 Art Deco County Citadel: rectangular two stories + basement, 100x55 ft, flat roof, red brick with limestone trim/coping/sills/foundation, recessed brick row every nine rows, slightly projecting west entry pavilion with raised facade, stone panel 'Gosper County Court House', three-part stair window, secondary north/south entrances with faceted stone surrounds, three-bay sections stepped forward from corner bays (also N/S), decorated concrete panels between 12-pane windows, large stone disks above second-story windows. Photo 1 (S+W facades) viewed.

## Match decision

Chosen score 115.0, dist 0.0 m point-in-footprint, name-sim 1.00, area 468.8 m2, 15.6x29.9 m vs nomination 16.8x30.5 m. Margin huge.
Chosen GERS `737d5e4a-cd98-445e-9a06-b671e86f55c5` v1, score 115.0, dist 0.0 m,
area 468.8 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-99.86096020, 40.58782002), never the NRHP point
(-99.86100813999997, 40.587758327000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.8×30.0 m bbox on footprint axes (u east, v north),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 8.2 m / total 8.9 m from nomination form, story count and
photo proportion. Wall [0.55, 0.3, 0.24, 1], roof [0.45, 0.43, 0.4, 1], accent [0.82, 0.78, 0.68, 1], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge — 90000961

Scores: 4/3/3/4/5 = 3.8
Verdict: PASS
Largest discrepancy: east long-facade windows are buried behind the stepped-forward bay boxes, leaving a near-blank east elevation in the render
footprintProblem: none

Independent judge ne1-0 (did not sculpt). Evidence: Section 7 + Photo 1 (S/W); render-90000961.png.
Massing/roof: rectangular two-story flat-roof block, projecting/raised west pavilion and stepped bays match 100x55 ft nomination. Openings: west three-bay sections, corner bays, N/S entrances and three-part stair window present; east windows placed at x=7.8 behind boxes to x=8.25 do not read. Features: limestone bands/foundation, name panel, stone disks and spandrel panels present in code but small/flat in render; faceted surrounds not modelled. Materials: red brick + limestone palette correct. Footprint: name-sim 1.00, point-in, 468.8 m2 / 15.6x29.9 m vs documented 16.8x30.5 m.
Regression/detail: bay rhythm regular; disks/panel are signage-adjacent detail correctly present without lettering; no dormers/chimneys expected.
