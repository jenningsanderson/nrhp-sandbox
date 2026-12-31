---
nrhp_ref: '82000186'
name: Boise Junior High School
state: idaho
county: ada
city: Boise
address: 1105 N. 13th St.
gers_id: a41819a3-c754-49e3-865f-fa07ef1d707c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.20415597272726
lat: 43.625818836363635
eave_height_m: 10.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000186
sculpt: sculpt.py
anchor:
  lon: -116.20415597272726
  lat: 43.625818836363635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002d0000009dfccc0f120d5dc0e96514cb2dd04540bf982d59150d5dc09567b9c72dd045405458045a150d5dc01a3ed8182ad045403246da7c120d5dc0d97c5c1b2ad0454008c72c7b120d5dc01c64ed4a26d045408d9d4bcc0e0d5dc06f62484e26d045408d9d4bcc0e0d5dc0fea666c526d04540ed4cfcac0d0d5dc0282614c726d0454064ae0caa0d0d5dc0e38bf67821d0454001e4dfc2150d5dc07e50bc6f21d045401926aebe150d5dc08212b06719d04540b8ac67ad0d0d5dc0528e137019d045402f0e78aa0d0d5dc0d83c581014d04540041665db0e0d5dc0aebdaa0e14d04540cf75d0db0e0d5dc09c38149914d04540b5c8d177120d5dc01fbb0b9414d045408b492476120d5dc04ad05fe811d0454085a059c8120d5dc0b51089e711d045405000c5c8120d5dc091aa37b412d0454038ec08f1120d5dc091aa37b412d04540cdabdff1120d5dc03140a20914d0454061376c5b140d5dc008c1f40714d04540937a05581a0d5dc02efaaf181ad0454075d1ebaa1b0d5dc08f988f5a17d04540636996ba1a0d5dc0f5914a6716d04540b0e99cfa1b0d5dc03d1c6ed113d045405aa20e86150d5dc0ca5f10470dd0454079904369140d5dc08179c8940fd045405c4fbeea120d5dc0abf875960fd04540f00e95eb120d5dc092544bdf10d045409d9d0c8e120d5dc0271422e010d045403e7eca8c120d5dc03a71dea40ed04540e2900da40b0d5dc09fac18ae0ed04540b97020240b0d5dc0346cefae0ed0454083d08b240b0d5dc01ce269430fd0454007cf8426090d5dc0da20ee450fd04540314e3228090d5dc03f0e396c11d045404e4d38aa090d5dc0aa4e626b11d045409025bdb9090d5dc0d9c4138b29d04540e43dbd08090d5dc06e84ea8b29d04540435dff09090d5dc03de070d52bd04540000979f30a0d5dc07ea1ecd22bd04540000979f30a0d5dc04974852d2cd04540093df60e120d5dc0a277cf262cd045409dfccc0f120d5dc0e96514cb2dd04540
  bbox:
  - -116.2048327
  - 43.6254052
  - -116.2036764
  - 43.6263975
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

# 82000186 — Boise Junior High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story flat-roofed brick and concrete school, long angular W-shaped plan, 318 feet 7 inches block along North Thirteenth Street, three wings extending to rear, maximum depth 161 feet 9 inches at central gymnasium section, end pavilions, two main entrances at either end of centered terrace, brick pilasters between vertical pairs of tall windows cresting above flat cornice, three sets of five bays either side of eight-bay entrance group (photo from southeast)"

## Match decision

Point-in footprint front bar 97 m matches documented 318 ft 7 in; outline depth 93 m far exceeds documented 49 m maximum and includes a diagonal southwest merged addition, so documented W plan inset with demoted plinth for the remainder.
Chosen GERS a41819a3-c754-49e3-865f-fa07ef1d707c v2 score 90.0 dist 0.0 m
area 5134.1 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.20415597272726, 43.625818836363635), never the NRHP point
(-116.20396079299996, 43.62582023500005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 10.5 m / total 12.4 m from documented dimensions
where given and photo proportion. Wall [0.58, 0.32, 0.22, 1], roof [0.36, 0.32, 0.29, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Wing depths from documented maximum and footprint W read; gymnasium central wing height from photo proportion.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: 93 m-deep merged outline leaves a diagonal demoted plinth wing southwest of the documented W plan
footprintProblem: too-big
Front bar, entrances, pilastered tall-window bays and three rear wings read correctly in elevation and plan, but the footprint far exceeds the documented 161 ft 9 in maximum depth and the extra plinth mass caps the verdict.
Fix round (stage-5): demoted plinth quieted further -- 0.12 m tall, inset 0.25 m, cap strictly inside outline so the diagonal southwest remainder no longer overshoots; front tall paired windows widened to 1.8 m. Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: 93 m-deep merged outline still leaves a diagonal plinth wing southwest of the documented W plan
footprintProblem: too-big
Front bar with pilastered paired tall windows, two entrances and three rear wings matches the 318 ft 7 in documented block and southeast photo, and the quieted 0.12 m plinth no longer overshoots. In plan/iso the diagonal southwest plinth remainder is still plainly present beyond the documented 161 ft 9 in maximum depth, capping footprint fit at 2. End pavilions are blank-ish; no other regression.
