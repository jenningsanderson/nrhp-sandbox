---
nrhp_ref: '78001031'
name: Christian Church
state: idaho
county: ada
city: Boise
address: 9th and Franklin Sts.
gers_id: ce94b237-6545-4111-8090-48a0000a09a0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.20073475
lat: 43.620707425
eave_height_m: 8.0
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001031
sculpt: sculpt.py
anchor:
  lon: -116.20073475
  lat: 43.620707425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007b3f7febd40c5dc0294586b075cf45401ae31ea6d80c5dc0aaa1687979cf45405ff6a1c1dc0c5dc008dd6ffe70cf4540c1520207d90c5dc0f2c0b6346dcf45407b3f7febd40c5dc0294586b075cf4540
  bbox:
  - -116.2009739
  - 43.6205202
  - -116.2004956
  - 43.6208946
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001031 — Christian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Hexagonal dome rebuilt as a panelized hexagonal drum in wall material (not cream trim) with arched stained-glass drum windows on all six faces and a steep hexagonal dome to 15.0 m + cross; gable pitches steepened; NE entry portico given triple arches, substantial columns with capitals, entablature, steps and raised sandstone foundation band; south-wing windows widened and repeated on the north side; rear/end walls fenestrated; corner buttresses; eave cornices. Rectangular outline still overstates the wing/gable plan — too-big cap stands.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick Romanesque church on raised sandstone foundation; northeast corner entry, two gables, hexagonal dome; large round-arched stained-glass gable windows, four rectangular windows below; south gabled wing with six windows each story. Photo front from northeast.

## Match decision

Candidate 0 named Hill City Church (present occupant), point-in, 35.0x22.3 m, area 783 m2 at 9th/Franklin. Rectangular outline overstates wing/gable plan, so blocks inset on demoted plinth. Rejected First Presbyterian and Immanuel candidates 134-260 m away.
Anchor = footprint ring vertex-mean (-116.20073475, 43.620707425), never the NRHP point
(-116.20068112799999, 43.62075505700005). County verified Ada in matches record.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 54.8 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 8.0 m / total 15.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.54, 0.32, 0.24, 1], roof [0.36, 0.33, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Dome/gable junction simplified; stained glass shown plain dark; south wing width inferred.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 78001031 Christian Church (stage-3)
Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: Hexagonal dome is a squat dark pyramid with no drum windows; outline overstates plan (too-big)
footprintProblem: too-big

Brick Romanesque massing with two gables, south wing and large arched gable windows is recognisable, and south wing has six windows per storey as documented. But gable pitch is far too low, dome/drum lacks the arched stained-glass drum windows (cream slit only), NE entry portico is thin cream columns with no triple arches, steps or raised sandstone foundation, and most windows are tiny slits. Rear is blank brick. Rectangular 35.0x22.3 m / 783 m2 outline overstates wing/gable plan; blocks inset on thin plinth but too-big cap stands. Height 15.1 m, 10,666 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: hexagonal dome drum and its arched stained-glass windows are clipped/hidden by the roof in every view, leaving a dark pyramid; outline too-big
footprintProblem: too-big

Brick gables, south wing rhythm, triple-arch portico, buttresses and fenestrated rear are present, but the signature dome/drum from the NPS photo does not read and gable pitch remains low. Rectangular outline overstates the wing/gable plan. Candidate byte-identical to stage-5; 14,108 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
