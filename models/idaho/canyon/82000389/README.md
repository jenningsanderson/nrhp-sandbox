---
nrhp_ref: '82000389'
name: Peckham Barn
state: idaho
county: canyon
city: Wilder
address: N of Wilder on US 95
gers_id: 04b0efb1-0c87-47cf-accf-c611be5ac344
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-small
identity_confidence: medium
lon: -116.910347
lat: 43.6835975
eave_height_m: 4.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000389
sculpt: sculpt.py
anchor:
  lon: -116.910347
  lat: 43.6835975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a1f31abb443a5dc02497ff907ed74540de8d0585413a5dc02497ff907ed74540de8d0585413a5dc07689eaad81d74540a1f31abb443a5dc07689eaad81d74540a1f31abb443a5dc02497ff907ed74540
  bbox:
  - -116.910445
  - 43.68355
  - -116.910249
  - 43.683645
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000389 — Peckham Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 5. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

large 70x40ft balloon-frame gambrel roof large gabled cupola pointed hay-door hood east, shiplap slate blue white barge/corner/window/door frames, west facade double sliding doors loft three 4-over-4 sash, east similar large sliding hay door gable, south/north small four-light windows, north large second-story hay door platform, square cupola astraddle gambrel two sash north/south louvered east/west gable each exposure. Photo view from northeast.

## Match decision

nearest E-W outline dist7.0m area166m2 15.8x10.5m vs documented 21.3x12.2m: footprint too-small (ML under-outline), model at documented scale centered on anchor; rejected N-S building 23.5m west (farm shed/house fabric, wrong gable orientation).
Anchor = footprint ring vertex-mean (-116.910347000, 43.683597500), never the NRHP point
(-116.91016473199994, 43.683660832000044). Overture 2026-12-16.0, GERS 04b0efb1-0c87-47cf-accf-c611be5ac344 v2,
score 33.0, dist 7.0m, area 165.7m2.
footprintProblem: too-small. Identity confidence: medium.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 4.6 m / total 12.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.36, 0.46, 0.56, 1], roof [0.3, 0.28, 0.26, 1], accent [0.10, 0.14, 0.18, 1], texture wood.
Gaps: documented scale extends beyond outline; platform/slide omitted. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Gambrel upper ridge lowered to 9.6 m and gabled cupola raised astraddle it on a flashing base (walls 8.8-11.0 m, roof to 12.4 m total, sash/louver faces re-seated) so it is no longer buried; hay-door hood bracketed. Barn kept at documented 21.3x12.2 m. footprintProblem: too-small (outline under-measures the documented barn). Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.5/3.5/2.5/4.0/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Gabled cupola is largely buried in the gambrel ridge and the documented 21.3x12.2 m barn exceeds the too-small outline
footprintProblem: too-small

Final scores: 3.5/3.5/3.5/3.0/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Gambrel profile is flattened, truncating the gable-end hay door, and slate blue reads near-navy
footprintProblem: too-small
