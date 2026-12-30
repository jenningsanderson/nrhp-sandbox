---
nrhp_ref: '77001574'
name: Holy Resurrection Church
state: alaska
county: Kodiak Island
city: Kodiak
address: Mission Rd. and Kashevaroff St.
gers_id: ee58f1fb-a73f-4820-9e00-70a9f5eccde0
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -152.40221000000003
lat: 57.78905208
eave_height_m: 5.2
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001574
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: a113a899-41ab-4e7e-bac2-16995ca41ae4
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -152.40221000000003
  lat: 57.78905208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000004002356bdf0c63c043e7902ffce44c4053149e86de0c63c02cbf677ffbe44c4060837467dc0c63c0c5bf74fffde44c40f9556fc3de0c63c0987ed30506e54c40f2a3d068e10c63c04c35b39602e54c404002356bdf0c63c043e7902ffce44c40
  bbox:
  - -152.40252685546875
  - 57.788917541503906
  - -152.4019012451172
  - 57.78925323486328
publishable: false
---

# 77001574 - Holy Resurrection Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "pews which occupy the 35' x 23' nave"; ikonostas separates sanctuary; basement social rooms
- "St. Herman's Pastoral School, immediately to the northwest of the church building" (merged-footprint neighbour, not modelled)
- Photo p.1: white church, square entry tower with paired arched windows, octagonal drum with louvered arch, large onion dome with three-bar cross, hip-roofed entry porch on posts, wide steps; nave gable behind tower

## Match decision

Nearest candidate ee58f1fb, 21.8 m from NRHP point, 689.7 m2 irregular pentagon, score 18.2, accepted assumptively (<=25 m, flagged). Polygon is far larger than the church (nave 35 x 23 ft) and merges the church with St. Herman's Pastoral School immediately northwest (text), so footprintProblem=one-of-several; the church alone is modelled in the southeast part of the polygon. No other candidate within 235 m.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

White siding, verdigris/grey-green onion dome and roofs (B&W photo; dome tone mid-grey), dark trim. Nave eave 5.2 m, tower 9.5 m, dome top 13.5 m + cross.

## Gaps

- Section 7 text is fragmentary in the digitized nomination (interior only); exterior from Photo p.1.
- Church position within merged polygon is approximate (southeast part).
- Stage 5: Second onion dome now modelled over the apse; siting within the merged polygon still approximate (SE part).

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 3.5 / openings 3 / features 2.5 / materials 3.5 / footprint 2, mean 2.90, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `one-of-several`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): second, smaller onion dome added over the sanctuary/apse (octagonal drum with arched lights emerging from the hip roof, onion profile, three-bar cross; top ~9.4 m + cross), replacing the bare nave cross of stage 3; arched windows added to tower sides and sanctuary sides for a regular arched rhythm; church position within the merged church+school polygon remains unverified and footprintProblem stays `one-of-several`. Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/4.0/3.5/2.0), footprintProblem `one-of-several`.
