---
nrhp_ref: '66000954'
name: Russian-American Company Magazin
state: alaska
county: Kodiak Island
city: Kodiak
address: Main St. and Mission Rd.
gers_id: 29eedc2b-0519-47a9-b8bb-3086d4ff4c05
status: finished
held_reason: null
lon: -152.40341
lat: 57.787681925
eave_height_m: 5.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000954.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000954.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000954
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
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -152.40341
  lat: 57.787681925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ca501553e90c63c0609ad832cfe44c40abed26f8e60c63c0a6684018d3e44c407de71725e80c63c0e64b5e53d6e44c409d4a0680ea0c63c00bbe1f6dd2e44c40ca501553e90c63c0609ad832cfe44c40
  bbox:
  - -152.4036407470703
  - 57.787567138671875
  - -152.40318298339844
  - 57.78779220581055
publishable: true
---

# 66000954 - Russian-American Company Magazin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "rectangular log structure covered with horizontal redwood lap siding. It has two full stories and an unfinished attic. The building measures 36 feet by 72 feet, exclusive of a one-story porch which extends across the southeast facade and is partially enclosed with glass"
- "enclosed one-story shed housing a heating plant attached to the northeast end"; "bay window" on southwest first floor
- "gable roof is shingled and is steeply pitched... with an additional center front facade gable. There is a single dormer in the rear, near the northeast end"
- "six (possibly seven) [windows] on the first floor front facade... In the front gable there were two windows"; two entries under front gable eaves
- Photo p.1: white lap siding, steep shingle roof, tall center front gable with paired window, porch posts across front, glass-enclosed porch bay left

## Match decision

Candidate 29eedc2b contains the NRHP point (0.0 m), 300.6 m2, score 90.0, accepted. 21.5 x 14.0 m rectangle matches documented 36 x 72 ft (11.0 x 21.9 m) magazin plus its southeast porch strip.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses. Candidate = stage 3.

## Palette / heights

White-painted lap siding over log, grey-brown shingle roof, dark trim. Eave 5.8 m (roof rises from first-floor ceiling per text), ridge 10.6 m.

## Gaps

- Second-floor side windows are in the roof slope zone per text; modelled as dormer/wall windows approx.
- Heating-plant shed at NE end approximated inside footprint end.

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.0/3.0/4.0/4.0), footprintProblem `none`.
