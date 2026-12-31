---
nrhp_ref: '78001033'
name: Idaho Building
state: idaho
county: ada
city: Boise
address: Bannock and 8th Sts.
gers_id: 09711805-d814-4854-8345-31b78a53acd0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2019409888889
lat: 43.616744133333334
eave_height_m: 21.0
total_height_m: 21.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001033
sculpt: sculpt.py
anchor:
  lon: -116.2019409888889
  lat: 43.616744133333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000004e4c721be80c5dc0c4b0c398f4ce4540aac99de3ed0c5dc0b6a8aa2bface454078a92226f20c5dc08b485ee7f0ce45406334e14ded0c5dc010ddfd3becce4540c33fb676ec0c5dc07604cb6cebce4540f3c98ae1ea0c5dc0ebcc98ddeece4540681f2bf8ed0c5dc066101fd8f1ce4540fe8579eaec0c5dc05feb5223f4ce4540e21c1abbe90c5dc09cb34f11f1ce45404e4c721be80c5dc0c4b0c398f4ce4540
  bbox:
  - -116.2022796
  - 43.6165596
  - -116.2016667
  - 43.6170096
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001033 — Idaho Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Modillion cornice built at scale (projecting slab + modillion rows) capping an ornate sixth storey distinguished by a heavy string course and round-arched top-floor windows; paired double-hung lights widened to 1.25 m; stone first storey given rustication coursing and segmental-arched storefronts instead of a cream band with black boxes; rear, east and light-court walls fenestrated in the bay rhythm. Total revised to 21.9 m for the cornice over the 21.0 m eave.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Six-story brick Second Renaissance Revival Idaho Building; stone first story, each side seven bays with paired double-hung sash in upper bays, corner bays single; ornate sixth story, modillion brackets and denticulated cornice. Photo front/side from northwest.

## Match decision

Candidate 0 named Idaho Building, dist 1.5 m, area 1,100 m2, notched light-court outline at Bannock/8th. Rejected Bannock/Fidelity/Hoff buildings.
Anchor = footprint ring vertex-mean (-116.2019409888889, 43.616744133333334), never the NRHP point
(-116.20184947699994, 43.61675637600007). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 56.2 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 21.0 m / total 21.9 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.52, 0.3, 0.22, 1], roof [0.36, 0.34, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Light-court notch kept as plinth remainder; terra-cotta panel detail simplified to bands.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 78001033 Idaho Building (stage-3)
Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Modillion cornice and ornate sixth storey absent — flat-topped slab with slit windows
footprintProblem: none

Six-storey brick block with stone first storey, seven-bay sides, paired upper sash and single corner bays, and a real light-court notch in plan, matching nomination massing; named footprint 1,100 m2, height 21.8 m. But the denticulated/modillion cornice that caps the photo is missing entirely, sixth storey is not distinguished, windows are narrow paired slits instead of large double-hung lights, ground floor is a cream band with black boxes, and rear/light-court walls are blank brick. Brick texture correct. 16,672 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: modillion cornice is a thin line and the ornate sixth storey is barely distinguished; windows remain narrow slits
footprintProblem: none

Six-storey brick block, stone first storey with arched storefronts, seven-bay rhythm, corner bays and real light-court notch match NPS massing, with rear/light-court fenestration. Candidate byte-identical to stage-5; 27,514 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.

## Final re-judge (stage-6)

Final scores: 3/4/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: ornate sixth storey is compressed to a frieze band with windows clipped by the modillion cornice
footprintProblem: none

Six-storey brick block, stone first storey with arched storefronts, seven-bay rhythm with paired double-hung lights, single corner bays, banded pilasters, spandrel panels, projecting denticulated cornice on street faces and real light-court notch match NPS massing. Sixth-storey scale is the remaining gap. 35,048 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature parapet/arcade/fleche/porch/turrets/cornice) checked against cached NPS Text/Photos in cache-tranche2-29, README evidence/match claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-6.gltf. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
