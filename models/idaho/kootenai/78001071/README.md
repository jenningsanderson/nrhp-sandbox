---
nrhp_ref: '78001071'
name: Coeur d'Alene Masonic Temple
state: idaho
county: kootenai
city: Coeur d'Alene
address: 525 Sherman Ave.
gers_id: 286bba67-5236-452b-9983-ed2191708508
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.7785267
lat: 47.67314755
eave_height_m: 9.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001071
sculpt: sculpt.py
anchor:
  lon: -116.7785267
  lat: 47.67314755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ee62f5a2d1315dc0fad005f52dd647403a7e03eed4315dc0653f41182ed647401c655820d5315dc0f3d0d27025d64740d0494ad5d1315dc08862974d25d64740ee62f5a2d1315dc0fad005f52dd64740
  bbox:
  - -116.7786332
  - 47.6730134
  - -116.7784202
  - 47.6732817
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 78001071 — Coeur d'Alene Masonic Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

two-story Renaissance Revival brick Masonic Temple raised foundation, centered inset bay terra-cotta Corinthian columns facade, entrance brick pilasters terra-cotta entablature, second windows fanlights brick round arches ornate keystones, brick pilasters Corinthian caps six side bays, iron cornice brick parapet modillions garlanded frieze. Photo front northeast, front narrow north, long side west/east.

## Match decision

named Masonic Temple outline 15.1x29.2m; NRHP point 88m NW locator offset, nearer unnamed outline is north of City Hall not 525 Sherman sequence, rejected.
Anchor = footprint ring vertex-mean (-116.778526700, 47.673147550), never the NRHP point
(-116.77888500699999, 47.674060041000075). Overture 2026-12-16.0, GERS 286bba67-5236-452b-9983-ed2191708508 v2,
score 16.7, dist 88.3m, area 440.3m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 9.2 m / total 10.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.53, 0.31, 0.23, 1], roof [0.33, 0.31, 0.29, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: fanlights plain arch; identity by name/address sequence. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Centered inset bay: recessed dark bay panel flanked by Corinthian columns r0.42 with capital blocks and entablature; garlanded frieze swags across front, modillion brackets on sides, side pilasters demarcating six bays.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Stage-6 fix (judge HELD round)

Black-void inset bay removed: brick inset panel behind openings with pale trim frame, Corinthian columns r0.5 proud at v15.55 with capital blocks and entablature, garlanded frieze; upper arch window reseated on panel (door no longer swallowed). Side sash regression fixed: windows widened (1.3/1.45m) and brick pilasters moved BETWEEN the six bays (were overlapping sash, making slits) with trim Corinthian caps. Brick parapet + iron-cornice coping, panelized hip roof/walls; openings proud pale frames, dark glazing. Wall brick [0.60,0.36,0.27] over light brick texture.
`rounds/stage-6.gltf` = `candidate.gltf` (byte-identical, clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged, footprintProblem: none). Render-verified vs stage-5, no regression (openings same count/wider, nothing floating). Awaiting independent re-judge; JUDGE.md unchanged. Status held.

## Stage-7 fix (stage-6 re-judge HELD round)

Burying inset-bay block (face z-15.0) removed; brick panel face now z-14.58 behind door accent (z-14.73) and upper-window accent (z-14.85), geometry-verified; proud trim door jambs/header, steps reseated to door face. Same-class: parapet raised, hip inset/lowered (ridge 10.05m below coping 10.15m, total ≤10.2m). `rounds/stage-7.gltf` = `candidate.gltf` byte-identical, clean no-args sculpt.py reproduction verified, FOOTPRINTS ring-mean anchor unchanged, footprintProblem: none. Render-verified front/plan (z-buffered, texture-aware) — entrance reads clearly. Awaiting final re-judge; JUDGE.md scores unchanged. Status held.

## Judge reviews

Scores: 4/3.5/2.5/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: Centered inset bay with Corinthian columns and garlanded frieze absent; plain brick box
footprintProblem: none
Final scores: 4/2.5/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Centered inset bay is a black void swallowing the facade (Corinthian columns invisible); side sash regressed to slits vs stage 3
footprintProblem: none

Stage-6 re-judge (independent): Black-void bay is gone, Corinthian columns stand proud with entablature, side sash are widened with pilasters between the six bays, and brick parapet/cornice/raised foundation read correctly; however the centered inset panel is blank brick in every front view and glTF geometry confirms the door/upper-window accent geometry (x +/-0.95, z -14.85..-14.49) sits behind the brick panel face (z -15.0), so the entrance is buried and steps lead to a blank wall. Grey hip roof also shows above the parapet.
Final scores: 3.5/2.5/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Centered entrance door and upper window are buried behind the blank brick inset panel; steps lead to a blank wall.
footprintProblem: none
Stage-7 fix applied (fixer, scores/verdict above unchanged): burying inset-bay block (walls v14.5..15.0, face z-15.0) removed; brick inset panel thinned to face z-14.58, behind door accent front z-14.73 and upper-window accent front z-14.85 (geometry-verified); proud trim door jambs/header added, steps reseated to door face v14.5; same-class roof fix - parapet raised, hip inset with ridge 10.05 below coping 10.15. rounds/stage-7.gltf = candidate.gltf byte-identical, no-arg sculpt.py reproduction verified, render-verified front/plan (door + upper window clearly read). Awaiting final re-judge.

Final scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Cream columns and entablature are blocky and the garlanded frieze/modillions barely read; the raised foundation is blank with no basement openings.
footprintProblem: none
Stage-7 final re-judge (independent, z-buffered texture-aware renders front/oblique/rear/sides/plan + glTF inspection): the centred door and upper window are now proud of the inset brick panel and clearly readable between the columns in front and oblique views (wall panel face z-14.58; door accent front z-14.73, upper-window accent front z-14.85), and the steps meet the door (step top y1.4 equals door bottom y1.4, steps extending to z-16.89). Six side bays with arched upper and rectangular lower windows, pilasters, brick parapet hiding the roof in elevation (ridge y10.05 below coping y10.15), raised foundation and red-brown rendered brick all read against the nomination photo and text.
