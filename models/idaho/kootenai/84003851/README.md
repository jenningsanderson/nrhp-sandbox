---
nrhp_ref: '84003851'
name: Post Falls Community United Presbyterian Church
state: idaho
county: kootenai
city: Post Falls
address: 4th and William Sts.
gers_id: fd66c287-d05f-4cec-9669-84946e228dba
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.94528988
lat: 47.71130075
eave_height_m: 5.6
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003851.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003851.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003851
sculpt: sculpt.py
anchor:
  lon: -116.94528988
  lat: 47.71130075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005a2327b87d3c5dc0995f72480fdb474011d8e610823c5dc0ab9c514e0fdb4740cf166b13823c5dc059d878550cdb47405fd4ee57813c5dc02f59cb530cdb4740b2d2495b813c5dc05b4645f707db47407e552e547e3c5dc0738813f307db4740bf16aa517e3c5dc053ed2eab0bdb4740b368f0ad7e3c5dc0e8ac05ac0bdb4740e90885ad7e3c5dc02321db430cdb47404f0240ba7d3c5dc0faa12d420cdb47405a2327b87d3c5dc0995f72480fdb4740
  bbox:
  - -116.9454392
  - 47.7111801
  - -116.9451733
  - 47.7114046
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

# 84003851 — Post Falls Community United Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

two joined frame churches white shiplap wood shingle roofs: former Methodist 50x32 sanctuary +14x28 Sunday school, Gothic windows, gable pierced aprons/eaves brackets, bell tower ground level nave/transept intersection lofty octagonal spire cross, round windows, louvered bell openings, south/east 8x12 Gothic windows, west four 3x8; former Presbyterian 30x52 gabled sanctuary, shiplap, shingled gable ends, double doors, two brick chimneys north. Photo southeast.

## Match decision

point-in Jacklin Arts & Cultural Center outline 400m2, joined buildings both in footprint.
Anchor = footprint ring vertex-mean (-116.945289880, 47.711300750), never the NRHP point
(-116.94530580199995, 47.71123897900003). Overture 2026-12-16.0, GERS fd66c287-d05f-4cec-9669-84946e228dba v2,
score 90.0, dist 0.0m, area 400.2m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 5.6 m / total 16.5 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.87, 0.86, 0.83, 1], roof [0.39, 0.35, 0.31, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: joined plan simplified L volumes; pierced aprons as trim bands. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Lofty octagonal spire rebuilt slender (r1.72, 10.15->16.0m + cross) on lowered bell tower; paired louvered bell openings with slats S/E, round windows below; two brick chimneys grounded on north wall (inset/outset) - no floating parts.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Stage-6 fix (judge HELD round)

Dark squat cone replaced: lofty WHITE slender octagonal spire (r1.5, 10.2-17.4m, seg=8, wall material) on octagonal transition + cross to ~18.6m total, per Section 7 'spire nearly as tall as the church building itself' and photo. White shiplap: wall baseColorFactor white [1,1,1,1] over light clapboard pattern texture, rendered white verified; dark shingle roofs panelized gables/hip, brick chimneys (roof mat) grounded north, Gothic windows widened, openings proud pale frames, dark glazing.
`rounds/stage-6.gltf` = `candidate.gltf` (byte-identical, clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged, footprintProblem: none). Render-verified vs stage-5, no regression (openings same count/wider, nothing floating). Awaiting independent re-judge; JUDGE.md unchanged. Status held.

## Judge reviews

Scores: 3.5/3.5/2.5/4/4 = 3.50
Verdict: HELD
Largest discrepancy: Two chimneys float detached; lofty octagonal spire made a squat cone, bell openings blobbed
footprintProblem: none
Final scores: 3.5/3.5/2.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Dark squat cone vs lofty white octagonal spire in photo; chimneys now grounded
footprintProblem: none

Stage-6 re-judge (independent): Lofty white octagonal spire (total height 18.58 m in glTF) with cross now matches Section 7/photo, white shiplap walls over clapboard texture, dark shingle gable roofs, joined L-plan volumes and large Gothic gable windows all read correctly. Chimneys remain oversized dark stacks, round tower window is a dark blob and spire shows clapboard banding, but none blocks identification.
Final scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: none blocking
footprintProblem: none
