---
nrhp_ref: '74000728'
name: Idanha Hotel
state: idaho
county: ada
city: Boise
address: 10th and Main Sts.
gers_id: d4d9e6ea-1144-4509-8f7d-a13b1dd427f4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2053977
lat: 43.61692755
eave_height_m: 15.5
total_height_m: 23.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000728.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000728.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000728
sculpt: sculpt.py
anchor:
  lon: -116.2053977
  lat: 43.61692755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000070c4a409250d5dc09c12b5d9fdce45408065a549290d5dc0c43afa04f5ce4540f3d0d270250d5dc0c02d0e1df1ce45409031772d210d5dc09805c9f1f9ce454070c4a409250d5dc09c12b5d9fdce4540
  bbox:
  - -116.205645
  - 43.6167332
  - -116.20515
  - 43.6171219
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 74000728 — Idanha Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Corner turrets given tall steep spires (18.1-23.5 m) with cornice rings and windows on the outward diagonal faces at every floor including the mansard level; mansard dormers enlarged to documented scale on three faces; west bay-window tiers deepened with wide front lights, angled side lights and tier caps; battlements modelled along the mansard base; cream string courses thinned; rear and east elevations fenestrated in the grid rhythm instead of near-blank with invented slits.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

"six-story brick structure" French/Chateau; "three round corner turrets" and two tiers of west bay windows; mansard roof at sixth floor with hip-roofed dormers; rusticated stone trim. Photo: corner turret, battlements, tall windows.

## Match decision

Candidate 1 is named Idanha Hotel, 36.4x23.1 m, dist 29.2 m from corner point, 6-floor scale. Rejected candidate 0 One Capital Center (point-in, 14 floors, wrong building) and Tenth and Main candidate.
Anchor = footprint ring vertex-mean (-116.2053977, 43.61692755), never the NRHP point
(-116.20568178599996, 43.616548943000055). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 54.9 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 15.5 m / total 23.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.52, 0.26, 0.2, 1], roof [0.3, 0.28, 0.27, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Turret/bay protrusions extend slightly beyond rectangular outline; rear fenestration omitted; storefront modernisation not detailed.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 74000728 Idanha Hotel (stage-3)
Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Corner turrets have squat cone caps, not tall spires, and mansard dormers/bay windows are token
footprintProblem: none

Six-storey brick block, three round corner turrets in plan, regular window grid and arched ground floor match nomination/photo in massing; named footprint 36.4x23.1 m, height 23.5 m. However turret windows are absent, west bay-window tiers are flat, mansard renders as a plain steep hip roof with slit dormers rather than hip-roofed dormers, and battlements/rusticated trim reduce to repeated cream bands. Rear elevation is near-blank with a few invented slits. Brick texture correct; trim bands overused but not blank volumes. 16,198 tris, panelised. Footprint none, but feature score below PASS threshold.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: corner turrets still carry squat cone caps, not the tall slender spires in the NPS photo, and mansard dormers/battlements barely read
footprintProblem: none

Six-storey brick block, three round turrets with floor windows, west bay tiers and fenestrated rear/east elevations are present. Zoom QA shows dormers as tiny clipped triangles in a plain dark mansard and battlements as a thin line, so the signature chateau silhouette is not recovered. Candidate byte-identical to stage-5; 20,654 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.

## Final re-judge (stage-6)

Final scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: corner turrets still carry squat cone caps, not the tall slender spires in the NPS photo, and battlements read as scattered blocks on the mansard break
footprintProblem: none

Six-storey brick chateau block with three round turrets and floor windows, two-incline mansard with proud hip-roofed dormers, west bay tiers and fenestrated rear/east elevations; massing and dormers improved. Turret-spire silhouette and battlements do not read at photo scale. 18,928 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature parapet/arcade/fleche/porch/turrets/cornice) checked against cached NPS Text/Photos in cache-tranche2-29, README evidence/match claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-6.gltf. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
