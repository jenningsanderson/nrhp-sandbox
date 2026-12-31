---
nrhp_ref: '82000331'
name: Roswell Grade School
state: idaho
county: canyon
city: Roswell
address: ID 18 and Stephan Lane
gers_id: 5ff2156a-b35d-4b8e-891b-0c3fe38d1215
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.961452
lat: 43.74872575
eave_height_m: 4.4
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000331
sculpt: sculpt.py
anchor:
  lon: -116.961452
  lat: 43.74872575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a64412bd8c3d5dc07841446adadf4540ee0a7db08c3d5dc07d7901f6d1df45409911de1e843d5dc0be688f17d2df4540514b732b843d5dc0eab46e83dadf4540a64412bd8c3d5dc07841446adadf4540
  bbox:
  - -116.961715
  - 43.748595
  - -116.961189
  - 43.748856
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

# 82000331 — Roswell Grade School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (judge fix), `stage-6.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 6. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

one-story 139ft2in lateral block hip-and-ridge to Highway 18, red brick concrete trim wide base/sills/continuous lintel/geometric insets/parapet coping, originally minimally U-shaped, 1956 rear addition solid rear, main roof laterally ridged end wings front-back lower pitch, front exactly symmetrical low peaked parapet each end, entrances inside margins end bays, triple restroom windows beside doors flanking centered five large windows stepped cresting, doubled figure-four brackets hipped overdoors, large central windows waist base to lintel. Photo view from northeast.

## Match decision

point-in rectangle score90 area1197m2 42.1x28.5m vs documented 42.4m frontage; rear addition included in rectangle.
Anchor = footprint ring vertex-mean (-116.961452000, 43.748725750), never the NRHP point
(-116.96136613999994, 43.748790635000034). Overture 2026-12-16.0, GERS 5ff2156a-b35d-4b8e-891b-0c3fe38d1215 v2,
score 90.0, dist 0.0m, area 1197.2m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 180deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 4.4 m / total 6.6 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.58, 0.3, 0.22, 1], roof [0.36, 0.32, 0.28, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: U-plan interior/rear addition not distinguished externally. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Single whole-rectangle hip replaced by minimally U-shaped plan: lateral-ridge front block, lower front-back end wings, 1956 rear addition closing the back, U court left open (bases/band split accordingly). footprintProblem: none. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Stage-6 fix (2026-12-31)

U-court overcorrection undone: front block deepened and dominant (lateral hip ridge, total 6.6→6.3 m), end-wing front-back roofs now stop at the front block instead of ringing the whole rectangle (donut), auditorium/rear addition fills the back leaving only a shallow 3 m court slot — 'minimally U-shaped, rear essentially solid' per nomination. Wall baseColorFactor white (texture carries colour). footprintProblem: none. Verified no-arg `sculpt.py` run (uv); `candidate.gltf` copied to `rounds/stage-6.gltf` and byte-identical (cmp), rendered at 4 azimuths and regression-checked against stage 5. Plain sash dark glazing [0.10,0.14,0.18] retained. JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 2.5/3.5/3.0/4.0/4.0 = 3.40
Verdict: HELD
Largest discrepancy: Single hip roof over the whole 42x28 m rectangle loses the lateral ridge, lower end wings and minimally U-shaped plan
footprintProblem: none

Final scores: 2.5/3.5/3.0/3.5/3.0 = 3.10
Verdict: HELD
Largest discrepancy: Minimally U-shaped plan became a huge open rectangular court ringed by roof, swamping the front block
footprintProblem: none

Final scores: 3.5/3.5/3.0/3.5/4.0 = 3.50
Verdict: PASS
Largest discrepancy: Shallow court slot still cuts the roof plan and parapet crests, concrete trim and overdoor brackets barely read
footprintProblem: none
