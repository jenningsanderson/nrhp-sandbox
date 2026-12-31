---
nrhp_ref: '01000021'
name: Rapids Roadhouse
state: alaska
county: Southeast Fairbanks
city: Delta
address: Mile 227.4 Richardson Hwy.
gers_id: b6a262bb-0e07-4da5-829d-61b0172e85ec
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -145.858689875
lat: 63.529428949999996
eave_height_m: 5.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000021
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: a113a899-41ab-4e7e-bac2-16995ca41ae4
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -145.858689875
  lat: 63.529428949999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d90b60257a3b62c0bd7383fcc7c34f40c45e28607b3b62c0bee94c90c7c34f401b6e1ba17a3b62c0805a56abc0c34f404b6b1d66793b62c07fe48c17c1c34f40d90b60257a3b62c0bd7383fcc7c34f40
  bbox:
  - -145.85882568359375
  - 63.52931594848633
  - -145.8585662841797
  - 63.529541015625
publishable: false
---

# 01000021 - Rapids Roadhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "The original roadhouse is a two-story log building on a square plan. Single story additions were built on the north, south, and east sides"
- "Today the roadhouse is shaped like an L with the long leg running north-south for about 120 feet parallel with the highway"
- "The original building has two stories and measures 19 by 25 feet. It is constructed with unpeeled spruce logs"; roof "now covered with metal", gable on pole rafters
- Photos p.1: dilapidated long low metal-roofed log ranges by the highway; p.2: two-story log gable block, small gable window, ruined log addition

## Match decision

Nearest candidate b6a262bb, 7.4 m from NRHP point, 181.6 m2, score 32.6, accepted assumptively (<=25 m rule, flagged). Its 23.7 x 7.6 m N-S rectangle is shorter than the documented ~120 ft (36.6 m) L-shaped roadhouse, so footprintProblem=too-small: it captures the long leg / original block, not the full L. Lodge at Black Rapids (86 m E) rejected as the separate 1950s complex.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

Weathered unpeeled spruce log (brown clapboard approx.), galvanized metal gable roofs. Two-story block eave 5.6 m, ridge 7.8 m; one-story wing eave 2.8 m.

## Gaps

- Footprint shorter than documented 120 ft L; east leg of the L not in footprint and not modelled beyond a stub addition.
- Window/door positions largely inferred; building dilapidated/boarded in photos.
- Stage 5: Stage-5 model deliberately exceeds the too-small footprint to restore the documented ~120 ft L; siting of the overhanging range along the highway axis is approximate.

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 3 / openings 2.5 / features 2.5 / materials 3 / footprint 2, mean 2.60, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `too-small`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): full documented L restored: original 19x25 ft (5.8x7.6 m) two-story block moved to the south end, 82 ft (25.6 m) one-story north addition series (15+16+14+19+20 ft sections), collapsed 10x12 ft south stub and three east-side rooms modelled, overall ~36.2 m vs documented ~120 ft (36.6 m) long leg -- the 23.7 m footprint cannot contain it, so the range overhangs the ring deliberately and footprintProblem stays `too-small` (anchor unverified); range fenestration regularized to the documented 8 front / 8 rear small sash at uniform size and rhythm, facade door + gable window kept; log walls darkened to unpeeled spruce with log-course banding on all ranges. Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.5/2.0), footprintProblem `too-small`.
