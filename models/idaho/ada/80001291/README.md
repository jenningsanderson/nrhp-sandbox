---
nrhp_ref: '80001291'
name: Tuttle, Bishop Daniel S., House
state: idaho
county: ada
city: Boise
address: 512 N. 8th St.
gers_id: 90434a9a-a59a-41df-9c2d-c48a74b95979
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.19984973846155
lat: 43.61902907692308
eave_height_m: 7.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001291
sculpt: sculpt.py
anchor:
  lon: -116.19984973846155
  lat: 43.61902907692308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000082305cc2c60c5dc0b72000dd3ccf45402fa292dfc70c5dc0f24c1e053ecf454099df1fa5c80c5dc07cda3c693ccf45406897ca36cb0c5dc009d16bfd3ecf4540f1bff0a5cb0c5dc0fe840e153ecf4540cdfd7a2acc0c5dc0dac298993ecf4540979f6527cd0c5dc0280af4893ccf454008443e9ecc0c5dc03b8f8aff3bcf45400e8e48cacc0c5dc0dcfc1aa43bcf45402d9386bfcb0c5dc0d082ab973acf4540df6b088ecb0c5dc0538fd9fe3acf45405e995c31c80c5dc07ebed29e37cf4540710d2208c60c5dc07c7e18213ccf454082305cc2c60c5dc0b72000dd3ccf4540
  bbox:
  - -116.2000216
  - 43.6188849
  - -116.1995869
  - 43.6191098
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001291 — Tuttle, Bishop Daniel S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Central two-storey Gothic window rebuilt as three mullioned lancets with a transom band instead of one solid black slab; stepped buttresses at the central bay, transept ends and corners; gable pitches steepened; round gable windows ringed with hubs; side/rear walls fenestrated with lancets; entry porch given columns and steps; eave cornice; plinth tightened to 0.18 m around the historic cruciform house (linked-addition remainder not modelled as slab — too-big cap stands).
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Tudor Gothic sandstone Bishop Tuttle House, cruciform, buttresses, lancet windows, outset gabled central bay with two-story mullioned Gothic window, coursed rock-faced Boise sandstone; 1968 addition linked by courtyard. Photo from west.

## Match decision

Candidate 0 point-in, area 427 m2 complex outline at 512/518 N 8th; historic cruciform inset on demoted plinth remainder (linked addition). Rejected candidate 1 neighbouring block and St Michael Cathedral candidate.
Anchor = footprint ring vertex-mean (-116.19984973846155, 43.61902907692308), never the NRHP point
(-116.19971235299994, 43.61903749900006). County verified Ada in matches record.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -34.5 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.0 m / total 11.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.64, 0.56, 0.47, 1], roof [0.34, 0.32, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: 1968 Funsten addition shown only as plinth remainder; diamond leaded glass shown plain; gable screens simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 80001291 Tuttle, Bishop Daniel S., House (stage-3)
Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: 427 m2 complex outline too-big; central two-storey Gothic window is a solid black slab, buttresses absent
footprintProblem: too-big

Cruciform sandstone house with gabled central bay, lancet windows and round gable window is recognisable and stone texture is plausible, height 11.4 m, inset on dark plinth remainder of the linked-addition outline. Gable pitch is low, buttresses are absent/token, the mullioned two-storey window renders as one huge black rectangle, side wall is blank, and entry/gable screens are simplified to a thin canopy. Too-big cap applies. 5,832 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: linked-addition outline remains too-big and gable pitch is low against the NPS photo, with buttresses faint
footprintProblem: too-big

Cruciform sandstone house, three mullioned lancets with transom replacing the black slab, stepped buttresses, ringed round windows, lancet side/rear fenestration and entry porch read; plinth tightened around the historic house. Candidate byte-identical to stage-5; 9,084 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
