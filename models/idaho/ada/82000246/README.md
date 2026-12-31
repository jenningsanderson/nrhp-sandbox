---
nrhp_ref: '82000246'
name: St. Mary's Catholic Church
state: idaho
county: ada
city: Boise
address: State and 26th Sts.
gers_id: 15e10498-f2c7-48f5-9bcf-246fa4d947be
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.22181198181819
lat: 43.631615904545455
eave_height_m: 4.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000246
sculpt: sculpt.py
anchor:
  lon: -116.22181198181819
  lat: 43.631615904545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000d2a8c0c9360e5dc070ce88d2ded045400ef5bbb0350e5dc07102d369ddd045408a69f008380e5dc0cc2b3295d9d0454015489a89330e5dc07ccfedcad3d04540e60819c8330e5dc023426d65d3d045403f7f901b340e5dc05f46b1dcd2d045405eb818a8310e5dc07e99deb4cfd04540e182c712310e5dc0d7dea7aad0d04540c96e0b3b310e5dc0b9c5fcdcd0d045402a55a2ec2d0e5dc08110244ad6d045400cc9c9c42d0e5dc00a6af816d6d04540950b957f2d0e5dc086713788d6d04540e3bfe5562d0e5dc01b8d32d1d6d04540113baea12f0e5dc025e7c41edad04540d0d556ec2f0e5dc0d86322a5d9d04540297ae063300e5dc0a897ce3ddad04540e71725e82f0e5dc0c6f2f807dbd045405de0f258330e5dc07cbec172dfd04540bc896bc6330e5dc011983dbfded0454050ea8145340e5dc07086d162dfd04540685a6265340e5dc06420cf2edfd045401aff999c350e5dc022591bbee0d04540d2a8c0c9360e5dc070ce88d2ded04540
  bbox:
  - -116.2221701
  - 43.6313387
  - -116.2215173
  - 43.6318586
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000246 — St. Mary's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Neo-Gothic red clinker brick church, gable-roofed long front-to-back ridge, 51ft4in facing State and 105ft2in back along Twenty-sixth, elongated raked eaves to low sidewalls, entrances in small gabled side porches near front corners, rear porch-ells, nave seven bays with square concrete-capped buttresses, triple narrow stained-glass windows per bay, front three large lancet windows and oculus, stylized metal steeple far back; rectory north, two-story brick, low hipped roof, centred stucco half-timber second-story bay over entrance. Photos: church from south, rectory from southwest.

## Match decision

Point-in 15e10498 named Saint Mary Catholic Church score112.5 area1422m2 merges church+rectory+link (documented church alone 15.6x32.0m=500m2); school candidate 327247f2 rejected (separate St Mary's Catholic School). Church and rectory inset at documented size on demoted plinth. Hence too-big.
Anchor = footprint ring vertex-mean (-116.22181198181819, 43.631615904545455), never the NRHP point
(-116.22186162199995, 43.63143591000005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -41.4 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.6 m / total 13.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.54, 0.3, 0.22, 1], roof [0.42, 0.4, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rectory dimensions from photo proportion; steeple simplified; buttress caps plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000246 St. Mary's Catholic Church (stage-3)
Scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Seven nave bays have single square windows not triple lancets, buttresses/steeple are tokens, and church+rectory sit inset on a large grey plinth.
footprintProblem: too-big
Evidence: NPS/photo: Neo-Gothic red clinker brick, 51'4"x105'2", raked eaves, gabled side porches, seven bays square buttresses triple stained glass, front three lancets+oculus, rear metal steeple; brick rectory stucco half-timber bay. Render: long gable, front lancets and brick texture present; oculus square, rectory bay token triangle. Footprint 1422 m2 merges church+rectory+link, cap too-big. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: church and rectory sit inset on the oversized merged-footprint plinth and the rear metal steeple is a token
footprintProblem: too-big
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (brick mean [0.52,0.29,0.21]) at az45/225 against NPS church/rectory photos. Steep raked-eave nave, buttressed bays, front triple lancets with round oculus and half-timber rectory bay read well; too-big caps footprint fit at 2.
