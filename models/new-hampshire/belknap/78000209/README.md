---
nrhp_ref: 78000209
name: First Freewill Baptist Church
state: new-hampshire
county: belknap
city: East Alton
address: N of Lovelock
gers_id: 66e90a39-da72-49c4-bda1-4031734f3d3c
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (belknap-0): tree-truncated ML footprint too
  small; rebuilt nave exceeds outline, rematch to full church footprint (JUDGE)'
lon: -71.19943555
lat: 43.51909995
eave_height_m: 5.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000209
sculpt: sculpt.py
anchor:
  lon: -71.19943555
  lat: 43.51909995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b439ce6dc2cc51c0d858d30671c2454091d61874c2cc51c0b939f0c572c24540bf3ad8acc4cc51c0194229b572c24540e39d8da6c4cc51c037610cf670c24540b439ce6dc2cc51c0d858d30671c24540
  bbox:
  - -71.1995041
  - 43.5190723
  - -71.199367
  - 43.5191276
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (belknap-0): tree-truncated ML footprint
    too small; rebuilt nave exceeds outline, rematch to full church footprint (JUDGE)'
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000209 — First Freewill Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Text + Photos viewed: c.1826 First Freewill Baptist Church, clapboard on cut stone, gable-front west, corner pilasters partial entablature abbreviated returns, front two 4-panel doors wide architraves, central 8/8 window, three second-story gallery windows above, four 16/12 windows each side, rear two first-story + gable light, forward belfry on clapboard tower pilasters/entablature, square flushboard belfry louvered openings, cross-gable roof weathervane, original bell. Photo front confirms proportions/belfry.

## Match decision

Assumptive nearest: 66e90a39 score32.2 dist7.8m area64.3m2 11.1x6.2m; ML outline narrower/shorter than photo proportions (likely tree-truncated), flagged. Rejected 0627b0ae 15.4m east smaller/lower (outbuilding) and larger houses south/north. identity_held.
Chosen GERS `66e90a39-da72-49c4-bda1-4031734f3d3c` v4, score 32.2, dist 7.8 m,
area 64.3 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.199435550, 43.519099950), never the NRHP point
(-71.19940306399997, 43.51919731800007).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at 0°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.
5. Stage-5 fix (`rounds/stage-5.gltf` = candidate): footprint identity unfixable in geometry (ML outline tree-truncated), so nave rebuilt at photo proportions (13.0x7.6 m centred on anchor, exceeding 11.1x6.2 m outline) with forward tower, louvered belfry openings on all four faces, corner/tower pilasters, abbreviated returns, cut-stone foundation; documented front/side window rhythm kept regular.

Heights eave 5.4 m / total 8.4 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

## Judge reviews

# Judge review — 78000209 First Freewill Baptist Church
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Rematch/rebuild on full church footprint; ML outline 11.1x6.2 m is narrower/shorter than photo proportions.
footprintProblem: too-small
Gable-front clapboard church with forward two-stage belfry and cross-gable cap matches front photo proportions in form.
Two front doors, central window, three gallery windows and four tall side windows follow Section 7 exactly.
Pilaster/entablature bands and weathervane finial are present; belfry louvers are single dark openings.
Assumptive nearest outline appears tree-truncated, so footprint fit 2 holds an otherwise passable model.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Rematch to a full church footprint; rebuilt nave deliberately exceeds the tree-truncated ML outline.
footprintProblem: too-small
Photo-proportioned nave, forward tower, four-face louvered belfry, pilasters/returns and cut-stone foundation improve silhouette and detail with documented window rhythm retained. Geometry now exceeds the 11.1x6.2 m outline, so footprint fit remains 2 and verdict is held despite mean above 3.5. Same mean as prior 3.60, better building, unresolved footprint.
