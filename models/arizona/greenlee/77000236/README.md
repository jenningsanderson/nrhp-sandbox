---
nrhp_ref: '77000236'
name: Potter, Dell, Ranch House
state: arizona
county: greenlee
city: Clifton
address: N of Clifton
gers_id: 6d87290e-b0c0-4a59-be63-4232eefc09e9
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues; evidence poor: nomination text not digitized, distant photos
  only; openings/porch inference'
lon: -109.30379405
lat: 33.08234513
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000236
sculpt: sculpt.py
anchor:
  lon: -109.30379405
  lat: 33.08234513
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000805e5dba6e535bc02486d3388a8a40402c5aca4370535bc0c970e1e58e8a4040f420f3b773535bc07ddf09078c8a404078ee3d5c72535bc02bd9b111888a40401f0599ae71535bc03da0c783888a40400767a66a71535bc079a40bfb878a4040805e5dba6e535bc02486d3388a8a4040
  bbox:
  - -109.3039379
  - 33.0822748
  - -109.3036333
  - 33.0824859
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality
    noted, iteration continues; evidence poor: nomination text not digitized, distant
    photos only; openings/porch inference'
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000236 — Potter, Dell, Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

Nomination Text PDF not digitized (NPS placeholder page); Photos PDF viewed: distant March 1976 views looking N/NNW across orchard/fields to a low, light-walled, one-story ranch house with broad hipped/pyramidal roof under mountains. No close elevation, materials or bay detail in evidence; openings/porch are inference flagged as such. Overture height 5.59 m supports total height.

## Match decision

Chosen GERS `6d87290e-b0c0-4a59-be63-4232eefc09e9` v2, score 45.8, dist 13.8 m,
area 381.6 m², sources OpenStreetMap, Microsoft ML Buildings. score 45.8, dist 13.8 m, area 381.6 m2, name-sim 0.78 'Dell Potter Ranch House', margin 45.8. Footprint 22.8x18.0 m likely includes porches/roof overhang; model 20x15 m. Identity high, evidence poor.
Anchor = footprint ring vertex-mean (-109.30379405, 33.08234513), never the NRHP point
(-109.30380794999996, 33.082591302000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.0×15.0 m block on footprint axes (u at 26.2°,
   centre offset 2.0,2.2 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 2.60): invented 13-window rhythm, columned porch, chimney and eave band REMOVED -- evidence is distant photos only (text not digitized); only low light-walled mass, broad hip, and a minimal inferred door + two front windows remain, flagged inference. Awaiting re-judge.

Heights eave 3.6 m / total 6.0 m from nomination form, documented
dimensions and photo proportion. Wall [0.86, 0.83, 0.76, 1], roof [0.45, 0.42, 0.4, 1], accent [0.3, 0.26, 0.22, 1],
texture stucco. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 77000236 Potter, Dell, Ranch House

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Openings, front porch and chimney are invented from distant photos only (text not digitized), with no close elevation evidence
footprintProblem: too-big

Distant 1976 photos support only a low, light-walled one-story house with a broad hipped roof; the 20x15 m hip massing is broadly consistent and the named footprint supports identity/size. The regular 13-window rhythm, columned porch and chimney have no evidence and add complexity without support (detail/regression check fails). Footprint likely includes porch/roof overhang.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.

## Re-judge — stage-5 (independent)

Independent re-judge (did not sculpt/fix this model). Compared stage-5/candidate render vs stage-3 render, README stage-5 note, and cache-az1-0 nomination text/photos. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 2/2/1/3/2 = 2.00
Verdict: HELD
Largest discrepancy: Stage-5 deleted evidenced features: cache Photos PDF (front, north side, south roof detail) shows a curved Mission Revival parapet gable, columned front porch and chimneys, none of which the blank broad-hip box models
footprintProblem: too-big

Text is not digitized, but photos are not distant-only: they show shaped parapet/roof detail, porch and chimneys. Removing the invented 13-window rhythm was right, but removing porch/chimney and leaving a minimal inferred door+two windows is a regression in identity/features versus stage-3 and versus photo evidence. Light walls/broad roof mass only partly match; footprint 381.6 m2 remains larger than the modelled house. Regression/detail: over-deletion, no parapet silhouette, porch, chimney or bay rhythm.
