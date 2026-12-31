---
nrhp_ref: '76000676'
name: Roosevelt School
state: idaho
county: kootenai
city: Coeur d'Alene
address: 1st and Wallace Sts.
gers_id: 070d5b8f-12d9-473b-85b4-18112b465c24
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: high
lon: -116.785062531
lat: 47.677091887
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000676.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000676.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000676
sculpt: sculpt.py
anchor:
  lon: -116.785062531
  lat: 47.677091887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000002d793c2d3f325dc05a52a4b1acd6474056968d7340325dc0e90c8cbcacd64740e550757e40325dc08bf61d68aad64740a4c0a7de3f325dc079b93e62aad64740eb9d1be43f325dc0a9cd4939a9d64740811b73e83e325dc0d951e630a9d6474015db49e93e325dc062abbafda8d647401cb5c2f43d325dc0922f57f5a8d6474087f5ebf33d325dc04a97fe25a9d64740ff147df43c325dc07a1b9b1da9d64740b73709ef3c325dc0d8c17751aad6474076a73b4f3c325dc05b446f4caad64740e7ec53443c325dc0541fa397acd6474063c0481e3e325dc0605793a7acd64740f26327173e325dc0cb918433aed64740f2bcaf253f325dc030cdbe3caed647402d793c2d3f325dc05a52a4b1acd64740
  bbox:
  - -116.7851864
  - 47.6770312
  - -116.7849284
  - 47.6771923
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000676 — Roosevelt School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1905 two-story brick school Queen Anne/Romanesque, four classrooms projecting bays east/west each five windows group three dominating, raised black basalt basement, cream pressed-brick band + segmental arches + sill bands + corbel course, hipped roof, shingled belfry low square tower south facade front bay above entry, louvered round-arched openings two each side, fish-scale shingles tower + low porch over entry. Photo looking north to front.

## Match decision

named Roosevelt Inn dist32.6m; outline includes north addition protrusion demoted, school block inset south; nearer unnamed outline rejected against name.
Anchor = footprint ring vertex-mean (-116.785062531, 47.677091887), never the NRHP point
(-116.78453503999998, 47.67695000300006). Overture 2026-12-16.0, GERS 070d5b8f-12d9-473b-85b4-18112b465c24 v2,
score 24.6, dist 32.6m, area 231.1m2.
footprintProblem: too-big. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 7.2 m / total 11.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.53, 0.29, 0.21, 1], roof [0.31, 0.29, 0.27, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: north addition demoted; belfry louvers plain arch. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Demoted north-addition slab shrunk and lowered 3.3->1.45m; belfry raised with paired louvered round-arch openings front and two each side, louver slats, low hip cap.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Judge reviews

Scores: 3.5/3.5/3/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Demoted north-addition slab dominates rear; belfry squat without louvered openings
footprintProblem: too-big
Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Demoted north-addition slab remains in oversize outline (too-big cap) despite louvered belfry fix
footprintProblem: too-big
