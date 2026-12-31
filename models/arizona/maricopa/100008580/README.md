---
nrhp_ref: '100008580'
name: Knorpp, Walter Wesley, House
state: arizona
county: maricopa
city: Phoenix
address: 77 East Country Club Dr.
gers_id: db5ec8f4-6173-4c52-9ff6-23f4596e9456
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06010855
lat: 33.48060395
eave_height_m: 3.2
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008580
sculpt: sculpt.py
anchor:
  lon: -112.06010855
  lat: 33.48060395
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000067d65240da035cc0992b836a83bd40404f948444da035cc07ade8d0585bd40404af1f109d9035cc04b5af10d85bd40404af1f109d9035cc02750c42286bd4040f7e461a1d6035cc0c7478b3386bd40402769fe98d6035cc04c8e3ba583bd4040d40e7f4dd6035cc04c8e3ba583bd4040ec504d49d6035cc01d3ee94482bd40407520eba9d5035cc01d3ee94482bd40402d5a80b6d5035cc0f0daa50d87bd40402769fe98d6035cc0205f420587bd40400f27309dd6035cc0c022bf7e88bd404061ff756eda035cc04faf946588bd40407841446ada035cc0fd885fb186bd404001dd9733db035cc02c0dfca886bd40403161342bdb035cc069a7e67283bd40406c79e57adb035cc069a7e67283bd4040b33f506edb035cc060c9552c7ebd4040726a6798da035cc060c9552c7ebd40402ba4fca4da035cc0c9af1f6283bd404067d65240da035cc0992b836a83bd4040
  bbox:
  - -112.060271
  - 33.480413
  - -112.059916
  - 33.480728
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008580 — Knorpp, Walter Wesley, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Knorpp House, Country Club Dr; NPS stub, no web description found. Irregular L footprint 409m2 modelled as low hip-roof ranch ranges, painted brick inferred from neighbourhood era, flagged.

## Match decision

Chosen GERS `db5ec8f4-6173-4c52-9ff6-23f4596e9456` v2, score 36.3, dist 3.7 m,
area 408.6 m². score 36.3 dist 3.7m margin 16.2 over similar neighbour; identity probable
Anchor = footprint ring vertex-mean (-112.06010855, 33.48060395), never the NRHP point [-112.05999999999995, 33.480556000000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 3.2 m / total 4.6 m. Palette wall [0.86, 0.78, 0.66, 1], roof [0.48, 0.38, 0.3, 1], texture brick;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): porch lowered/attached clear of the hip and inside footprint, generic west windows added within flagged inference, chimney seated. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 100008580 Knorpp, Walter Wesley, House

Scores: 2.5/2.5/2/2.5/3.5 = 2.60
Verdict: HELD
Largest discrepancy: form wholly inferred from L footprint — hip ranch ranges, porch, chimney and painted brick unverified
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Weakest/inferred: NPS stub, no web description found per README. Renders front/opposite; renderer ignores brick TEXTURE.

## Critique
Massing: two hip ranges in L, invented heights. Openings: regular invented windows/door, bowtie dark glass, several blank walls. Features: entry porch slab/posts and chimney invented. Materials: painted-brick inference capped. Footprint: modelled bbox close to fp -15.1..17.9/-21.1..13.7, porch overhangs north ~1.3m; identity probable margin 16.2.

## Regression / detail check
Regression/detail: regular rhythm but no evidence; hip-roof pale shard triangles, porch slab cuts hip. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3/3/2.5/2.5/3.5 = 2.90
Verdict: HELD
Largest discrepancy: form wholly inferred from L footprint — hip ranch ranges, porch, chimney and painted brick unverified
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Strip-panel openings clean and regular on previously blank walls, entry porch inside footprint clear below hip eave and attached, chimney seated, bbox close to footprint, no bowtie, accent dark glass only. No evidence regression, but also no evidence: NPS stub and no web description, so massing/openings/features/materials remain inference-capped. Brick texture ignored by renderer.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
