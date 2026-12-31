---
nrhp_ref: '79000765'
name: McCarthy, Judge Charles P., House
state: idaho
county: ada
city: Boise
address: 1415 Fort St.
gers_id: 3cd61c07-03b5-4eaf-b2fa-c0a2e9f60af2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.20551499999999
lat: 43.625446499999995
eave_height_m: 6.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000765.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000765.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000765
sculpt: sculpt.py
anchor:
  lon: -116.20551499999999
  lat: 43.625446499999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002634492c290d5dc02f6d382c0dd04540f8fd9b17270d5dc06bd3d85e0bd045400bb77c24250d5dc09e78ce1610d0454039ed2939270d5dc062122ee411d045402634492c290d5dc02f6d382c0dd04540
  bbox:
  - -116.205638
  - 43.625347
  - -116.205392
  - 43.625546
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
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

# 79000765 — McCarthy, Judge Charles P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Documented cube restored: main block inset to a near-cube (11.5 x 11.75 m) instead of a long slab, with deep wood-banded eaves (projecting roof-tone slabs) and a pent eave over the first storey all round; windows regrouped as horizontal bands of plain sash with wall piers on front, both sides and rear; sun-room shrunk, given a low hip roof and glazing bands on three sides in wall material (not a cream slab); chimney in wall material with roof cap; plinth tightened to 0.18 m around cube + sun-room. Outline still larger than the cube — too-big cap stands.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Prairie duplex, "basically a cube covered with a slab roof" pitched to very low hip, small sun-room at right, pent eave over first story, light stucco, deep wood-banded eaves, windows in horizontal bands. Photo from north.

## Match decision

Candidate 0 dist 7.7 m, 18.6x11.9 m, height 7.45 m at 1415 Fort; cube inset at front with sun-room, remainder demoted plinth. Rejected smaller neighbouring houses candidates 1-2 (110-136 m2, lower) as less consistent with duplex/height.
Anchor = footprint ring vertex-mean (-116.20551499999999, 43.625446499999995), never the NRHP point
(-116.20545520699994, 43.625290377000056). County verified Ada in matches record.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 58.9 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.4 m / total 7.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.82, 0.78, 0.7, 1], roof [0.34, 0.3, 0.26, 1],
accent [0.10, 0.14, 0.18, 1], texture stucco; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Candidate identity is closest/height-consistent but neighbouring houses are similar; rear inset corner not modelled; Wright plan details simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79000765 McCarthy, Judge Charles P., House (stage-3)
Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: Documented cube renders as a long blank slab; outline too-big and identity only height-consistent
footprintProblem: too-big

Low-hip slab roof, pent eave line, light stucco and sun-room are present, but the 'basically a cube' Prairie duplex is modelled as an elongated box with completely blank side/rear walls, square black windows instead of horizontal window bands with deep wood-banded eaves, a cream slab chimney and cream sun-room box (trim-material secondary volume). Candidate 18.6x11.9 m is larger than the cube, inset at front on demoted plinth; neighbouring houses are similar, so match confidence is low and too-big cap stands. Height 7.8 m, 2,606 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: outline remains larger than the documented cube, so the too-big cap stands despite the restored near-cube inset
footprintProblem: too-big

Prairie cube is restored with deep wood-banded eaves, pent eave, horizontal window bands on all sides, shrunk sun-room with glazing bands and wall-material chimney; plinth tightened. Identity confidence and outline remain the limit. Candidate byte-identical to stage-5; 4,026 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
