---
nrhp_ref: '80000755'
name: Elevation of Holy Cross Church
state: alaska
county: Bristol Bay
city: South Naknek
address: In South Naknek
gers_id: 79e9a97d-b401-4a10-94f3-b1589e91eab7
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -157.0047774
lat: 58.714996533333334
eave_height_m: 3.3
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000755.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000755.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000755
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: e83475c1-e1cb-4f30-9afa-8b0a029b5d33
  judge_agent: 658966cf-3f6d-4f9a-84c5-029fad2bea6b
  fix_agent: null
  rejudge_agent: 42a3c9ce-71ab-4445-961a-a0634d1c1443
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -157.0047774
  lat: 58.714996533333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000217aaddf27a063c03993db9b845b4d40137c783b27a063c0ab54f597825b4d4073fd16f825a063c03937b753845b4d40c81ddbd726a063c002188513875b4d4060d1089127a063c0d9565815865b4d4019af795527a063c09eb47059855b4d40217aaddf27a063c03993db9b845b4d40
  bbox:
  - -157.00486755371094
  - 58.71491622924805
  - -157.00462341308594
  - 58.71506118774414
publishable: false
---

# 80000755 - Elevation of Holy Cross Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "a modest church building, reportedly constructed soon after 1900, in the style and of the dimensions of the preceding small R.O. church at Naknek, prior to its enlargement"
- "main chamber... original north and south wall lighting by three sets of windows... entry vestibule... finished. The building's exterior is neatly painted white and the two roofs are neatly shingled in red"
- "Along the south wall of the vestibule is a rack with two medium-sized bells... modest R.O. crosses near the east and west ends of the higher roof ridge line"
- Photo p.1: white church, dark/red steep gable roofs, lower vestibule gable with door, three tall side windows, bell rack foreground.

## Match decision

Assumptive: nearest candidate `79e9a97d` 12.7 m (score 27.3, unnamed, irregular 11.2x10.7 m outline), next 35.6 m. Accepted flagged; footprintProblem wrong-shape (provisional). Model to photo proportions inside outline.

## Stages

1. Massing: main chamber + west vestibule, steep gables.
2. Openings/features: three tall sashes each side, vestibule door/steps/side windows.
3. Materials/refinement: foundation band, ridge-end crosses, two-bell rack south of vestibule, stovepipe.
5. Judge fix (stage 5): longer/narrower chamber with lower gable pitches, stepped-down vestibule, white walls with red roofs, three tall regular windows per side, single light vestibule door, small two-bell rack on platform south of vestibule, invented black band/stovepipe removed. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

White clapboard, red shingle roofs, dark trim. Eave 3.6 m, ridge cross 6.6 m (photo proportion).

## Gaps

- No nomination dimensions for this church itself; size from photo proportions inside irregular outline (footprint too-big/wrong-shape recorded). Identity assumptive.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.60. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.0/4.0/2.0), footprintProblem `too-big`.
