---
nrhp_ref: '85002090'
name: Bayview School II
state: idaho
county: kootenai
city: Bayview
address: Careywood Rd.
gers_id: 6968530c-b718-469c-9fe8-5c5083045353
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: medium
lon: -116.564045617
lat: 47.983637317
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002090
sculpt: sculpt.py
anchor:
  lon: -116.564045617
  lat: 47.983637317
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007cf31b261a245dc0f0dc7bb8e4fd474000998c1917245dc03ed6e7c5e4fd4740adb13a2817245dc0b70dfed9eafd474034cef0b01a245dc04095e4caeafd4740c371cfa91a245dc0a105b2e8e7fd4740810f142e1a245dc0604436ebe7fd47407cf31b261a245dc0f0dc7bb8e4fd4740
  bbox:
  - -116.5641291
  - 47.9835425
  - -116.5639099
  - 47.9837296
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 85002090 — Bayview School II

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

ca1911 square wood-frame school about45x45ft front north gable wing 18x36ft, painted clapboard plain corner boards, truncated hipped roof low belvedere crest, pyramidal open belfry near north end wing, banks double-hung sash north/east/west, rubble stone foundation, two brick chimneys south main + southeast wing, NE porch removed NW porch shed roof. Photo northwest belfry/wing/main hip.

## Match decision

candidate dist11.7m area306m2 vs documented main+wing ~248m2, model at documented dims inset west/north.
Anchor = footprint ring vertex-mean (-116.564045617, 47.983637317), never the NRHP point
(-116.56375524699996, 47.983671798000046). Overture 2026-12-16.0, GERS 6968530c-b718-469c-9fe8-5c5083045353 v4,
score 28.3, dist 11.7m, area 305.9m2.
footprintProblem: too-big. Identity confidence: medium.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 5.2 m / total 8.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.85, 0.84, 0.8, 1], roof [0.37, 0.34, 0.31, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: belvedere/belfry simplified; identity by dims/location south Careywood Rd. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Window banks densified: six double-hung sash east and west main block, four on wing front and each wing side, four south; belfry louver slats; two brick chimneys embedded (wall material, not roof).
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Judge reviews

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Model inset in oversize outline, medium identity; window banks sparse, belfry/belvedere simplified
footprintProblem: too-big
Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Model inset in oversize outline, medium identity; belvedere/belfry barely read despite densified window banks
footprintProblem: too-big
