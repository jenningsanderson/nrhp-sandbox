---
nrhp_ref: '82000181'
name: Boise Junior College Administration Building
state: idaho
county: ada
city: Boise
address: Boise State University campus
gers_id: 75d2634c-c68d-4767-b2af-19a4d7482462
overture_version: 2
status: finished
held_reason: null
lon: -116.20466397999999
lat: 43.60367916
eave_height_m: 9.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000181
sculpt: sculpt.py
anchor:
  lon: -116.20466397999999
  lat: 43.60367916
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000097f7dd19120d5dc09cdabeec43cd45407e50bc6f210d5dc001f15fc54ecd454023ba675d230d5dc07b0b900d49cd45403d618907140d5dc016f5ee343ecd4540af923424130d5dc0f1e489d640cd454097f7dd19120d5dc09cdabeec43cd4540
  bbox:
  - -116.2052835
  - 43.6034609
  - -116.2042298
  - 43.6039664
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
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

# 82000181 — Boise Junior College Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"long shallow 274 feet by 64 feet 8 inches red brick building with terra cotta trim, two stories, neo-Tudor Gothic, square four-story bell tower rising from roof to right of entry pavilion, shallow projecting wings cross lateral block at each end, central crosswing with entry pavilion front and lecture room rear, terra cotta coping for low stepped cresting, window framing and panels between stories, windows multi-light tripled in each bay four bays between entrance and end wings (photo from northeast)"

## Match decision

Point-in Administration Building footprint 84.0x21.6 m converging with documented 83.5x19.7 m plus cross wings; named neighbouring campus buildings rejected.
Chosen GERS 75d2634c-c68d-4767-b2af-19a4d7482462 v2 score 107.2 dist 0.0 m
area 1802.6 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.20466397999999, 43.60367916), never the NRHP point
(-116.20462559299995, 43.603584640000065).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 9.5 m / total 17.0 m from documented dimensions
where given and photo proportion. Wall [0.52, 0.28, 0.2, 1], roof [0.3, 0.27, 0.25, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Tower exact plan position from photo/text (right of entry); stepped cresting simplified to parapet bands.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/2/3/4/4 = 3.2
Verdict: HELD
Largest discrepancy: four-story bell tower is squat/wide and the glazed entry pavilion and tripled multi-light bays are missing
footprintProblem: none
Long shallow red-brick massing and cross wings match the documented 274x64 ft plan and point-in footprint, but renders show single sparse windows, blank stretches, and a low tower block instead of the tall narrow tower and terra-cotta-trimmed triple windows in text and photo.
Fix round (stage-5): bell tower rebuilt narrow/tall (5.5 m square plan to 17.0 m total, stepped cresting, tall paired lights); glazed entry pavilion added (three tall lights over arched entry, terra-cotta piers, steps); every bay tripled (three plain tall lights) front and rear. Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: end-wing and rear elevations remain largely blank despite the tripled front bays
footprintProblem: none
Stage-5 fix verified: bell tower is now narrow (5.5 m square) and rises to 17.0 m total with paired lights and stepped cresting, the glazed entry pavilion with three tall lights over the arched entry is present, and front/rear bays are tripled as documented. Long shallow 274x64 ft red-brick massing, cross wings and terra-cotta bands match text and photo; cresting is token and some end walls are blank, holding openings/features at 3. No regression in plan or footprint fit.
