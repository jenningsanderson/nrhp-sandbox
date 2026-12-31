---
nrhp_ref: '77000461'
name: Coeur d'Alene Federal Building
state: idaho
county: kootenai
city: Coeur d'Alene
address: 4th and Lakeside
gers_id: 604f43d0-de90-4129-adf6-8df9f8c44990
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.781582813
lat: 47.674549481
eave_height_m: 11.0
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000461.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000461.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000461
sculpt: sculpt.py
anchor:
  lon: -116.781582813
  lat: 47.674549481
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000001ab3db1d08325dc0eb19677858d64740d2ec702a08325dc08c03f92356d647405070b1a206325dc0158bdf1456d64740a98a04ae06325dc0e754320054d6474063fb7f8b04325dc0f35e10ec53d647406917789304325dc0f464485f52d647405f61c1fd00325dc01db6e33c52d6474065389ecf00325dc060cec7105bd647403f0e942504325dc0783ea8305bd647405d6c5a2904325dc0c01eb86f5ad647406e02c23d05325dc04fd99f7a5ad6474057c0f34105325dc0c63d4cb159d647400eaf35a506325dc01437b8be59d64740f76c67a906325dc0cd5ce0f258d647408bfb8f4c07325dc0735996f958d64740149a7f4f07325dc0af5dda7058d647401ab3db1d08325dc0eb19677858d64740
  bbox:
  - -116.7817484
  - 47.6743847
  - -116.7812995
  - 47.6746579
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

# 77000461 — Coeur d'Alene Federal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

three-story cast stone/brick Adamesque Federal building, first-story round-arched openings, cast-stone quoins, ornate terra-cotta portico two engaged columns double doorway entablature denticulated cornice sculpted eagle/flagstaff, terra-cotta frieze/garland panels/plaques/cornice, tiled hipped roof rectangular dormers either end, 93x114ft T-shaped two-story brick rear wing. Photo front/side from southeast.

## Match decision

named Coeur d'Alene Federal Building point-in-footprint; T outline main east block + rear west wing modelled at documented heights.
Anchor = footprint ring vertex-mean (-116.781582813, 47.674549481), never the NRHP point
(-116.78134731899996, 47.674604600000066). Overture 2026-12-16.0, GERS 604f43d0-de90-4129-adf6-8df9f8c44990 v2,
score 115.0, dist 0.0m, area 747.2m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 11.0 m / total 13.6 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.33, 0.25, 1], roof [0.46, 0.31, 0.23, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: eagle simplified, not token-modelled; dormer count per photo. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Terra-cotta portico at scale: engaged banded columns r0.40, deep entablature, dentils, pediment with grill tympanum, sculpted eagle (body+spread wings) seated on pediment + flagstaff; end dormers enlarged to 3.6m-wide photo scale; garland panels between 2nd/3rd stories; rear wing hipped with side window bays (was blank slab).
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Stage-6 fix (judge HELD round)

Cast-stone first story (trim walls 0-5.05m) with red-brick upper stories, alternating cast-stone quoin blocks, portico enlarged (columns r0.52, entablature/dentils/pediment proud) with eagle body/head/5.2m spread wings + flagstaff at photo scale. Panelized walls (2.0m) and panelized hipped roofs; openings proud with pale trim frames (pad 0.15) and dark glazing. Wall baseColorFactor brick [0.63,0.39,0.29] over light brick pattern texture (rendered brick, not white); cast stone is trim material.
`rounds/stage-6.gltf` = `candidate.gltf` (byte-identical, clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged, footprintProblem: none). Render-verified vs stage-5, no regression (openings same count/wider, nothing floating). Awaiting independent re-judge; JUDGE.md unchanged. Status held.

## Judge reviews

Scores: 3.5/3.5/2.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Terra-cotta portico/eagle absent, dormers token; rear wing a blank slab-roofed block
footprintProblem: none
Final scores: 3.5/3.5/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Terra-cotta portico/eagle still token at render scale; all-brick walls vs cast-stone/brick photo
footprintProblem: none

Stage-6 re-judge (independent): Cast-stone first story with round-arched openings, red-brick upper stories and alternating corner quoins now match Section 7/photo; enlarged terra-cotta portico with engaged columns, entablature and steps reads at facade scale, garland bands present, T-plan with two-story rear wing and hipped tiled roof retained. Eagle/flagstaff still small above the pediment and end dormers read partly as solid roof boxes, but neither blocks identification.
Final scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: none blocking
footprintProblem: none
