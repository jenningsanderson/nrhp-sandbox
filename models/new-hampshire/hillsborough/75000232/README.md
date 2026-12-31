---
nrhp_ref: 75000232
name: Ash Street School
state: new-hampshire
county: hillsborough
city: Manchester
address: Bounded by Ash, Bridge, Maple, and Pearl Sts.
gers_id: 36fbe419-6029-4f6c-b7ba-209fbe2115cb
overture_version: 2
status: finished
lon: -71.454320728
lat: 42.996118678
eave_height_m: 10.5
total_height_m: 34.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000232
sculpt: sculpt.py
anchor:
  lon: -71.454320728
  lat: 42.996118678
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000006d4782ba12dd51c0993ff042847f45402c9d0fcf12dd51c0518df227857f45406c55b71f15dd51c0d485b3b6847f4540a8cc28f114dd51c05e899bae827f45404820144a15dd51c08e55ef15827f4540713d659016dd51c088f4dbd7817f4540b3a2bc4516dd51c0fb17528f7e7f454007d2c5a615dd51c0e90885ad7e7f45409c638a8315dd51c03d0d18247d7f4540fcfb315214dd51c05bb0f95d7d7f4540ba23ad4214dd51c01a0923ac7c7f45402cb7b41a12dd51c0c694fe147d7f45400982114512dd51c06ce7a0f07e7f45406e4a1ef411dd51c0ad60657e7f7f4540aa51fea410dd51c07100fdbe7f7f45409e8c3bef10dd51c087646df8827f454080fdc68d11dd51c004b463d9827f454015ebafb211dd51c010e61b76847f45406d4782ba12dd51c0993ff042847f4540
  bbox:
  - -71.4545022
  - 42.9959922
  - -71.4541409
  - 42.9962511
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000232 — Ash Street School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no model).
Status held: judge 3/3/2/4/3 = 3.0 HELD, unsure-match; stage-5 fix applied, awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1874 French Style ornamented pilastered brick, 2 stories + basement + roof story, slated mansard, Greek cross arms 88x32ft, towers 18ft square NE+SW angles, granite underpinnings/sills/entrance stairs/belt courses, tall narrow arched-top 1st + rounded 2nd windows, wide attic dormers tall narrow windows small pediments; SW main tower 112ft to base of 8ft weathervane support, high mansard ornamented top, 4 round black clock faces on roof, paired round-top louvred bell openings, round windows below; NE tower 70ft shallow pyramidal roof central wooden ornament; 4 entrances broad porticoes bracketed hoods. Photo SW tower corner viewed.

## Match decision

assumptive identity_held reassigned: rejected top Ash Street Inn score42.7 dist76.9 188.9m2 (name-sim only, house size); chosen 36fbe419 score35.8 dist4.2 553m2 cross/tower plan size matches 88x32ft Greek cross + 18ft towers, current name Silvertech. Chosen GERS `36fbe419-6029-4f6c-b7ba-209fbe2115cb` v2, score 35.8,
dist 4.2 m, area 553.0 m². Anchor = footprint ring vertex-mean
(-71.454320728, 42.996118678), never the NRHP point [-71.45419955199998, 42.996267267000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (frame u at -7°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, steps, finials/clocks as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): Cross-arm hip roofs rebuilt as steep slate mansard frustums; SW tower pyramid replaced with high mansard carrying four clock discs on its roof faces, paired louvred bell openings with slats below, round windows below those, spike to documented 112 ft; NE tower shallow pyramid + ornament to 70 ft; wide attic dormers seated in mansards (also fixing dormer argument order); four broad bracketed entrance porticoes with doors, columns, hoods, brackets and steps at arm ends.

Heights eave 10.5 m / total 34.1 m from nomination
form/story count and photo proportion (documented tower heights where stated).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 75000232 Ash Street School
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 3/3/2/4/3 = 3.0
Verdict: HELD
Largest discrepancy: Rebuild roofs as steep slate mansards with clock faces on the SW tower roof, paired louvred bell openings below, and the four bracketed entrance porticoes.
footprintProblem: unsure-match

Greek-cross massing, 18 ft towers, arched window rhythm, dormers and red-brick/slate palette are recognizable; reassigned 553 m2 cross/tower footprint converges in size/form despite identity_held.
Low hip roofs and a plain pyramid SW tower miss the French/mansard silhouette; clock discs sit on vertical tower walls, not the high ornamented mansard, and total height/spike treatment is off the documented 112 ft + weathervane.
Only tower doors are shown—no four broad porticoes/bracketed hoods—and dormers/chimneys are regularized without the wide pedimented attic dormers in Section 7.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Portico doors overlap the central first-floor arm-end windows; clock discs are vertical planes intersecting the sloped SW mansard and bell slats appear on only two faces.
footprintProblem: unsure-match
Steep slate mansards, high SW tower mansard with roof clocks, paired bell openings, wide attic dormers, four bracketed porticoes and documented 112 ft/70 ft tower heights fix the prior silhouette failure.
Door/window overlap at each portico is an openings regression to fix next round, but bay rhythm elsewhere stays regular.
Improvement vs prior 3.00; pass bar met, identity remains assumptive so footprint fit stays 3.
