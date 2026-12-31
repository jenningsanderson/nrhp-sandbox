---
nrhp_ref: '85001126'
name: Davey, Harvey M., House
state: idaho
county: kootenai
city: Coeur d'Alene
address: 315 Wallace Ave.
gers_id: 515e091b-f56c-44d5-b4a9-e63a03f3adcb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: high
lon: -116.781725233
lat: 47.67704554
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001126
sculpt: sculpt.py
anchor:
  lon: -116.781725233
  lat: 47.67704554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000009850c1e105325dc0be4ae3bca4d647406ea301bc05325dc0c7702b73a9d647408b40ab8207325dc0cda32c8da9d647403226587707325dc026732cefaad64740ebdbee8a05325dc0f6c07dd3aad647404be4277a05325dc0302f1bf8acd647400eee186808325dc0429a0c22add647405be7847508325dc0d22c1a7cabd647401fb52eda08325dc0e469f981abd647409c3237df08325dc0de7eafd7aad64740f5d6c05609325dc04a35a26aaad647401968887409325dc0047ba75da7d64740ccfbee0c09325dc0811255aea6d64740cc15945808325dc0871744a4a6d64740e46e6b6608325dc05238cce1a4d647409850c1e105325dc0be4ae3bca4d64740
  bbox:
  - -116.7818271
  - 47.6769024
  - -116.7815843
  - 47.6771586
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001126 — Davey, Harvey M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1908 two-and-half-story red brick house rectangular plan full basement stone, front-facing gable roof two chimneys four pedimented dormers two each side, two-story segmentally arched facade windows three second center wider, panel band + three-part segmental attic window, first bay window + off-center door full front porch low hip tapered round columns paneled piers balustrade dentil frieze, west bay hipped, rear porch enclosed clapboard, 1/1 sash. Photo southwest front/side.

## Match decision

named Greenbriar Inn point-in, outline 370m2 includes east/north inn additions demoted, house inset west/south.
Anchor = footprint ring vertex-mean (-116.781725233, 47.677045540), never the NRHP point
(-116.78173728299998, 47.67694474000007). Overture 2026-12-16.0, GERS 515e091b-f56c-44d5-b4a9-e63a03f3adcb v2,
score 90.0, dist 0.0m, area 369.6m2.
footprintProblem: too-big. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 7.0 m / total 10.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.51, 0.27, 0.2, 1], roof [0.31, 0.28, 0.26, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: addition fabric demoted; porch columns simplified. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Inn-addition slab shrunk and lowered to 1.2m; exactly the two documented chimneys, embedded through roof slopes with caps (no extras, no float).
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Judge reviews

Scores: 4/3.5/3.5/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Demoted inn-addition slab along side; extra chimneys beyond documented two
footprintProblem: too-big
Final scores: 4/3.5/3.5/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Demoted inn-addition slab remains beside house (too-big cap) despite two-chimney fix
footprintProblem: too-big
