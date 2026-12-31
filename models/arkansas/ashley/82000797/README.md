---
nrhp_ref: '82000797'
name: Dean House
state: arkansas
county: ashley
city: Portland
address: Off US 165
gers_id: c1c528c8-9117-404f-8456-9271f46023a1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.51323705
lat: 33.2395257
eave_height_m: 4.3
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000797.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000797.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000797
sculpt: sculpt.py
anchor:
  lon: -91.51323705
  lat: 33.2395257
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000031c0f4acdae056c015ccf33ba89e4040d81e076fd9e056c0ec94fda9a79e4040978b9d95d9e056c063cb97bca69e4040fdcfab4bd7e056c0585128b0a59e4040aaa6da5dd6e056c04f7c105dab9e4040676325e6d9e056c0842d76fbac9e404031c0f4acdae056c015ccf33ba89e4040
  bbox:
  - -91.5133469
  - 33.2394314
  - -91.5130839
  - 33.239654
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000797 — Dean House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; footprint oversize. No judge scores claimed; awaiting independent judge.

## Evidence

c.1910 one-and-one-half-storey frame (cypress) raised southern cottage, steep gable roof extending to cover large wrap-around porch, high brick-pier foundation, Tuscan porch columns, two centrally located gable-roof dormers with half-timbering, fish-scale shingles on gable ends and accenting front dormers, simple rectangular shape, Charles L. Thompson design. Section 7 read; photo viewed (front long facade with porch and paired central dormers, viewed from east).

## Match decision

Chosen GERS `c1c528c8-9117-404f-8456-9271f46023a1` v4, score 35.6, dist 4.4 m,
area 389.4 m², sources Microsoft ML Buildings.
score 35.6, dist 4.4 m, area 389.4 m2, margin 35.6; rotated rectangular outline incl. wrap porch, front east long facade per photo. Identity confident; footprint oversize (porch/yard merge) - model inset within outline.
Anchor = footprint ring vertex-mean (-91.51323705, 33.2395257), never the NRHP point
(-91.51303671699998, 33.239599628000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 4.3 m / total 8.8 m from nomination form and
photo proportion. Palette wall [0.88, 0.84, 0.74, 1], roof [0.34, 0.33, 0.32, 1], accent [0.3, 0.34, 0.4, 1],
texture clapboard. Gaps/inference: Half-timbering/fish-scale simplified; porch extent approximated.

## Judge reviews

# Judge — 82000797 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: steep main roof extending to cover the wrap-around porch is modelled as separate messy shed porch roofs, obscuring the porch openings and Tuscan columns
footprintProblem: too-big

1.5-storey raised cottage, paired central gable dormers, high foundation, wrap porch and gable-end windows are present, but porch-roof geometry triangulates badly in render, half-timbering/fish-scale shingles are absent, and a chimney is modelled without clear nomination support in the evidence summary. Footprint is oversize (porch/yard merge) with model inset. Regression/detail: dormers correctly paired/central, window rhythm regular behind porch, chimney silhouette needs evidence check.
