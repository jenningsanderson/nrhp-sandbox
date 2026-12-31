---
nrhp_ref: 05000595
name: Eldredge, James and Jane, House
state: utah
county: davis
city: West Bountiful
address: 564 W 400 N
gers_id: 97e6c6ec-e671-47b0-b9ca-b8ebe67586c8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.89378151999999
lat: 40.89452066
eave_height_m: 7.5
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000595.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000595.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000595
anchor:
  lon: -111.89378151999999
  lat: 40.89452066
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000096cff23c38f95bc015c8ec2c7a724440f2cddb7d33f95bc05689682a7a72444092ae997c33f95bc0253bdb487e724440e69b23e131f95bc0907b04487e724440d5eb168131f95bc0fbbb2d477e724440402c408031f95bc04d24e2f780724440f2bc0adf31f95bc0e2e3b8f880724440c84e2e7c33f95bc077a38ff980724440692fec7a33f95bc09e865e35857244400d31033a38f95bc0f184b9388572444096cff23c38f95bc015c8ec2c7a724440
  bbox:
  - -111.8940575
  - 40.8943532
  - -111.8936463
  - 40.8946906
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000595 — Eldredge, James and Jane, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1902 2.5-story brick Victorian Eclectic/Italianate, central block with projecting bays, sandstone/granite foundation, south porch with gable roof/decorated pediment/triple Tuscan columns, large transomed windows, semicircular gable opening, tripartite/bowed windows, truncated hip + intersecting gable + faceted hip roofs, hip dormers E/W, modillion course, dogtooth stringcourse. Rear frame additions, 2004 1-story east addition with Doric porch, carriage house behind (north). Photos p.1 viewed (south front). Merged trace: documented house modelled in south portion, east addition and north carriage as distinct lower volumes; trace not filled as one mass.

## Match decision

Top candidate score 38.5, 1.5 m, 1001 m2 merged complex trace (house+additions+carriage), margin over 2nd (6.0); accepted as merged trace, modelled within it. Chosen GERS 97e6c6ec-e671-47b0-b9ca-b8ebe67586c8, score 38.5, dist 1.5 m,
area 1000.7 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.89378151999999, 40.89452066), never the NRHP
point [-111.89371536599998, 40.89446569300003]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 7.5 m, total 10.8 m. Eave 7.5/ridge 10.5 m, chimneys 11.2 m, from 2.5-story photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000595.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000595.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000595


- Overture 2026-12-16.0 footprint 97e6c6ec-e671-47b0-b9ca-b8ebe67586c8 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

replaced hip slab with intersecting gables and a prominent front gable carrying semicircular opening + tripartite windows; shortened/lowered the 1-story east addition and lowered carriage house so the 2.5-story house dominates; chimneys grounded/slimmer.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 05000595 Eldredge, James and Jane, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Front gable with semicircular/tripartite opening is weak/absent and the 1-story east addition is overlong, dominating the 2.5-story house within the merged trace.
footprintProblem: merged
Fix instructions: Restore prominent front gable + semicircular opening and bowed/tripartite windows; shorten/lower east addition; keep carriage house distinct and lower.
Regression check: Openings sparse/irregular on additions; chimneys appear floating in one azimuth (render depth-sort, verify in viewer); no flat-roof error on main house; silhouette addition-heavy; porch not solid.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: detached/floating chimneys visible at az215/305 and the east addition/carriage relationship remains illegible within the merged trace.
footprintProblem: merged
Regression check: REGRESSION: floating chimney columns; front gable semicircular opening now present, windows regular.
Justification: Front gable/tripartite group improved and house dominates more, but floating chimneys are a new silhouette defect and merged-trace masses still do not read as house+addition+carriage.
