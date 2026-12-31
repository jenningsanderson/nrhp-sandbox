---
nrhp_ref: '74000727'
name: GAR Hall
state: idaho
county: ada
city: Boise
address: 714 W. State St.
gers_id: 8b13888f-43c7-4191-a8f4-d18f8bcdd52c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.1998741
lat: 43.618652075
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000727
sculpt: sculpt.py
anchor:
  lon: -116.1998741
  lat: 43.618652075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002838abf4c90c5dc0df48450834cf4540a3a94313cd0c5dc0544a19822dcf45407a30ce84cb0c5dc09611cdf22bcf4540ffbe3566c80c5dc0b7cfcf7932cf45402838abf4c90c5dc0df48450834cf4540
  bbox:
  - -116.2000168
  - 43.6185287
  - -116.1997314
  - 43.6187754
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000727 — GAR Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Segmental-arch sash (shallow arch + keystones) replaces tall pointed arches, widened to 1.3-1.35 m; eave lowered to 6.6 m so the gable pitch steepens within the 9.6 m total, with projecting cornice slab and dentil rows on both long sides; rear gable fenestrated in the documented rhythm; plinth tightened to a 0.2 m slab around the documented 24.4 m length (outline remains longer/narrower than the documented 80x35 ft rectangle — wrong-shape cap stands, not cured by inset).
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

"two-story brick building 80' x 35'"; "gable end faces the street"; two second-floor sash over window+door; segmental arches with keystones; similar windows on long axis. Photo exterior toward north.

## Match decision

Candidate 1 is 26.8x9.3 m, area 249 m2, dist 25.3 m, converging with documented 24.4x10.7 m / 261 m2; inset to documented length on demoted plinth. Rejected candidate 0 Joe R. Williams Building (2,412 m2, 5 floors, point-in but wrong building) and candidate 2 (66 m2, too small).
Anchor = footprint ring vertex-mean (-116.1998741, 43.618652075), never the NRHP point
(-116.19957080199998, 43.618496261000075). County verified Ada in matches record.
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.1 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.6 m / total 9.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.56, 0.3, 0.22, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Footprint narrower/longer than documented rectangle; side bay count from photo/text, rear fenestration not invented beyond long-axis rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 74000727 GAR Hall (stage-3)
Scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Footprint 26.8x9.3 m is longer/narrower than documented 80x35 ft (24.4x10.7 m) rectangle
footprintProblem: wrong-shape

Two-storey brick gabled block with gable to street, two upper sash over door+window and long-axis rhythm as documented; brick texture colour correct (mean 0.54,0.28,0.21), thin demoted plinth. But windows render as tall pointed Gothic arches, not segmental-arched sash with keystones; rear fenestration is invented in the same rhythm and one long side is largely blank. Roof pitch is low and eaves/cornice absent. Candidate outline area 249 m2 converges in area but not shape; inset length on plinth does not cure narrow width, so wrong-shape cap applies. Height 9.6 m, 3,062 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: outline remains longer/narrower than the documented 80x35 ft rectangle, so the wrong-shape cap stands despite the tightened plinth
footprintProblem: wrong-shape

Segmental-arch sash with keystones, dentilled eave cornice and rear fenestration now read in my z-buffered texture renders, and the brick texture is correct. Windows remain tall and narrow against the NPS photo, and the inset documented length does not cure the narrow outline. Candidate byte-identical to stage-5; 4,884 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
