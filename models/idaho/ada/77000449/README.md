---
nrhp_ref: '77000449'
name: Moore-Cunningham House
state: idaho
county: ada
city: Boise
address: 1109 Warm Springs Ave.
gers_id: b374cc65-c6c5-404d-8979-48a2f00a2eee
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.18250925
lat: 43.6064375
eave_height_m: 7.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000449.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000449.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000449
sculpt: sculpt.py
anchor:
  lon: -116.18250925
  lat: 43.6064375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003be5d18db00b5dc0d9ec48f59dcd454030b95164ad0b5dc01553e9279ccd454090f5d4eaab0b5dc090a4a487a1cd4540b2632310af0b5dc0533e0455a3cd45403be5d18db00b5dc0d9ec48f59dcd4540
  bbox:
  - -116.182651
  - 43.606328
  - -116.182368
  - 43.606547
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000449 — Moore-Cunningham House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Tower rebuilt as a 45-degree diamond-plan prism with windows on its diagonal faces, open observation level (corner posts, no solid belvedere walls) and a steep truncated hip roof; main roof changed from plain hip to steep cross gables; west gable in dark cut-shingle tone, not blank cream; veranda rebuilt curving (arc deck and segmented arc roof) on rusticated stone column clusters with wall-material deck; rear and east elevations fenestrated in the documented rhythm. Carriage house still omitted — one-of-several stands.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Brick French chateau/Queen Anne mansion; three-story square tower at 45 degrees with open observation level and steep hipped roof; curving veranda on rusticated sandstone columns; west gable with cut shingling; carriage house southwest. Photo from northwest.

## Match decision

Candidate 0 is 19.8x16.7 m, area 326 m2, dist 17.2 m, at Warm Springs address; main house+veranda converge. Rejected far small candidates 420+ m away. Carriage house is second contributing building not in this footprint.
Anchor = footprint ring vertex-mean (-116.18250925, 43.6064375), never the NRHP point
(-116.18240438699996, 43.60666947800007). County verified Ada in matches record.
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 68.0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.5 m / total 14.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.54, 0.32, 0.24, 1], roof [0.32, 0.29, 0.27, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Tower modelled square in footprint frame rather than rotated 45 degrees in plan; carriage house omitted (not in chosen footprint); ivy/ornament simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 77000449 Moore-Cunningham House (stage-3)
Scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Square tower with open pyramidal belvedere and flat thin veranda replace the 45-degree tower and curving stone-column veranda
footprintProblem: one-of-several

Brick mansion massing, tower, west gable and porch are present and brick texture is correct, but main roof is a plain hip rather than the complex steep gables in the photo, tower roof is a pointed pyramid on thin posts instead of the steep truncated hip with open observation level, and the veranda is a flat slab on thin cream posts, not curving on rusticated sandstone column clusters. Rear elevation is a huge blank brick wall; west gable is blank cream trim; windows oversized black rectangles. Carriage house (second contributing building) omitted, hence one-of-several (not a cap). Footprint 19.8x16.7 m, height 14.5 m, 4,612 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: curving veranda columns read as cream slabs and windows are oversized black rectangles; carriage house omitted
footprintProblem: one-of-several

Diamond-plan tower with open observation level and truncated hip, steep cross gables, dark west gable and arc veranda are now present, with rear/east fenestration. Massing is still a heavy brick block against the ivy-covered NPS photo. One-of-several is not a cap; mean is below PASS. Candidate byte-identical to stage-5; 7,498 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
