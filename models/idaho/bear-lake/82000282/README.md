---
nrhp_ref: '82000282'
name: Lewis Barn
state: idaho
county: bear-lake
city: Paris
address: W. 2nd, North
gers_id: 91926715-9365-4115-a8b8-c24abbec395a
overture_version: 2
status: finished
held_reason: null
lon: -111.4060465
lat: 42.230894500000005
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000282
sculpt: sculpt.py
anchor:
  lon: -111.4060465
  lat: 42.230894500000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000090dac4c9fdd95bc06f8104c58f1d454090dac4c9fdd95bc018d2e1218c1d45405039268bfbd95bc018d2e1218c1d45405039268bfbd95bc06f8104c58f1d454090dac4c9fdd95bc06f8104c58f1d4540
  bbox:
  - -111.406115
  - 42.230839
  - -111.405978
  - 42.23095
publishable: true
footprint_problem: none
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
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000282 — Lewis Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Lewis barn W 2nd North: about 30ft square Paris hay/stock barn, rectangular centre with lean-to each lateral wall, true gambrel roof corrugated metal, hay loft easterly gable opening pentagonal with braced hay pulley above, vertical lumber centre, diagonal north lean-to, board-and-batten south lean-to, horizontal gable lumber. Photo from southeast.

## Match decision

Point-in chosen 91926715 v2 score90.0 dist0.0 area139m2 11.3x12.4m, centre+lean-tos converge with documented ~9.1m square plus lean-tos.
Anchor = footprint ring vertex-mean (-111.4060465, 42.230894500000005), never the NRHP point
(-111.40605950599996, 42.230926888000056).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.2 m / total 7.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.42, 0.36, 0.3, 1], roof [0.55, 0.56, 0.55, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard with per-region UV direction (vertical centre, diagonal north lean-to, board-and-batten south, horizontal gables); wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Lean-to door/window positions from photo; west door unseen, modelled closed vertical-board.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000282

Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: The roof profile is a straight steep gable, not the documented true gambrel, and the gable faces are blank white triangles.
footprintProblem: none

Centre-plus-two-lean-tos massing and ~30 ft square scale fit the point-in-footprint outline, and the corrugated-metal-grey roof colour is right. But the defining gambrel break does not read in profile, the easterly pentagonal hay-loft opening is a plain grey rectangle with only a token pulley, both gables get identical grey doors, and the lean-tos carry invented rows of three windows with the south lean-to blank cream instead of board-and-batten. Below standard on openings and features.

## Fix round (stage-5)

True two-slope gambrel with fully closed wall-material gable faces (was straight-gable read with blank triangles); pentagonal hay-loft opening on easterly gable only, invented lean-to window rows removed (one small photo-seen light kept), both lean-tos in wall material, framed sash throughout, panelized <=1.25 m.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Horizontal siding texture covers every wall, replacing the documented vertical centre lumber, diagonal north lean-to and board-and-batten south lean-to; both gables still carry identical plain grey doors.
footprintProblem: none

Stage-5 fix verified in z-buffered front/back/east/west/plan renders: true two-slope gambrel profile, closed wall-material gable faces, pentagonal hay-loft opening with pulley on the easterly gable only, invented lean-to window rows gone (one small light kept), lean-tos in wall material. Centre-plus-two-lean-tos massing and point-in-footprint scale remain correct and no regression seen, but openings/features/material direction keep the mean below the 3.5 pass line.

## Fix round (stage-6)
Documented sheathing directions now read per region (wall-texture UV remap in sculpt.py `siding_uv`): vertical lumber on central barn walls, diagonal boards on the north lean-to, vertical board-and-batten with proud battens on the south lean-to, horizontal lumber in the gables only. Identical grey gable doors replaced: east ground door is the narrow dark open doorway offset south as photographed; west door is a closed vertical-board door in wall material with proud ledges. Scores/verdict above unchanged; separate re-judge follows.

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: The corrugated-metal gambrel roof renders as flat grey planes and the hay pulley is a blocky token, so roof texture/detail lag the now-correct walls.
footprintProblem: none

Stage-6 fix verified in the east/west/south/north/iso renders of candidate.gltf (byte-identical to rounds/stage-6.gltf): centre walls vertical lumber, north lean-to diagonal on both its long wall and end walls, south lean-to vertical board-and-batten, gables horizontal lumber, exactly as the nomination documents. Doors are now differentiated — narrow dark open east doorway offset as photographed versus closed vertical-board west door — and the pentagonal hay-loft opening with pulley remains on the easterly gable only, with centre-plus-two-lean-tos gambrel massing and point-in-footprint scale unchanged. No regression; openings/features remain plain but adequate.
