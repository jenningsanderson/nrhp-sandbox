---
nrhp_ref: '79000763'
name: Artesian Water Co. Pumphouse and Wells
state: idaho
county: ada
city: Boise
address: Off ID 21
gers_id: 806ffc76-e028-4d42-ad0d-3ea23b3f473a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.1635431
lat: 43.604530975
eave_height_m: 5.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000763.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000763.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000763
sculpt: sculpt.py
anchor:
  lon: -116.1635431
  lat: 43.604530975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000080f4a853790a5dc0f8a8bf5e61cd454011a15bf9760a5dc00b7c45b75ecd4540c4094ca7750a5dc016c26a2c61cd4540345d9901780a5dc06e2f0ed363cd454080f4a853790a5dc0f8a8bf5e61cd4540
  bbox:
  - -116.1636552
  - 43.604453
  - -116.163431
  - 43.6046089
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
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

# 79000763 — Artesian Water Co. Pumphouse and Wells

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Cupolas rebuilt rectangular with hipped caps and louver openings on all four sides (not pyramidal caps); battered base skirt added; corner posts shortened to the eave and in wall material (no cream sticks above the eave); vertical board-and-batten ribs modelled on both long sides since the siding texture runs horizontal; invented rear windows reduced to one; roof pitch steepened; plinth tightened to 0.18 m around the documented 27x50 ft building. Outline still overstates it — too-big cap stands.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Tall one-story board-and-batten pumphouse, "approximately 27 x 50 foot", three battered sides, lower south addition making long saltbox profile, two rectangular cupolas straddling ridge, double-width west machine door. Photo from southwest.

## Match decision

Candidate 0 dist 3.5 m, 14.6x10.5 m, area 154 m2 at pumphouse point; documented 15.2x8.2 m inset in width on demoted plinth. Rejected far candidates 440+ m away.
Anchor = footprint ring vertex-mean (-116.1635431, 43.604530975), never the NRHP point
(-116.16360004399996, 43.604462580000074). County verified Ada in matches record.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -37.7 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 5.8 m / total 9.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.62, 0.55, 0.46, 1], roof [0.62, 0.62, 0.6, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Battered walls approximated vertical with corner timbers; reservoir/wells not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79000763 Artesian Water Co. Pumphouse and Wells (stage-3)
Scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Outline 14.6x10.5 m / 154 m2 overstates documented 27x50 ft (125 m2) — too-big; siding texture is horizontal, not board-and-batten
footprintProblem: too-big

Tall one-storey pumphouse with long saltbox profile, lower south addition, two ridge cupolas and double-width west machine door, as documented/photo; inset in width on thin plinth. Cupolas have pyramidal caps instead of rectangular form, battered walls are vertical with cream corner posts that protrude above the eave as sticks, rear windows appear invented, and wall texture is horizontal clapboard in brown rather than vertical board-and-batten. Grey roof plausible. Too-big cap applies despite correct inset. Height 9.6 m, 1,808 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: horizontal brown siding texture dominates the modelled vertical battens, against documented board-and-batten; outline too-big
footprintProblem: too-big

Tall saltbox pumphouse, south addition, rectangular cupolas with louvres, battered skirt, machine door and tightened 0.18 m plinth are present. Cupolas read as dormers with large black lights and material direction/colour is wrong against NPS photos. Candidate byte-identical to stage-5; 3,546 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
