---
nrhp_ref: 100011000
name: Oxford Hotel
state: colorado
county: huerfano
city: Walsenburg
address: 118 W. 6th Street
gers_id: 23c9a3a4-d4b4-4c76-8410-79c2a72eb92f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.78191766923077
lat: 37.62365857692308
eave_height_m: 10.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011000.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011000.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011000
sculpt: sculpt.py
anchor:
  lon: -104.78191766923077
  lat: 37.62365857692308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000764aac310d325ac0bb61dba2cccf42401045dcf703325ac094fd4eeed2cf42401b32795e05325ac0afeaac16d8cf4240f0d709d407325ac003c12d69d6cf424049939c5d08325ac002452c62d8cf42404ed4d2dc0a325ac0b01ef7add6cf424077ddb64a0b325ac07f942243d8cf4240116b96700d325ac0095053cbd6cf4240e833a0de0c325ac0871b4bb3d4cf4240c9737d1f0e325ac05e8830d9d3cf4240b2ef2f270d325ac0a7d0d446d0cf424046674fb80d325ac04e4354e1cfcf42408ea0e7050e325ac06c5cffaecfcf4240764aac310d325ac0bb61dba2cccf4240
  bbox:
  - -104.782112
  - 37.6234325
  - -104.7814922
  - 37.623791
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011000 — Oxford Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): no digitized nomination; inferred hotel form, complex simplified; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (none (not digitized))

Nomination not digitized. Oxford Hotel / La Plaza Inn, point-in named footprint 1300m2 54.1x32m complex. Three-story hotel block flat parapet INFERENCE; ML height 3.9m not used as total.

## Match decision

Chosen GERS `23c9a3a4-d4b4-4c76-8410-79c2a72eb92f` v2, score 90.0, dist 0.0 m,
area 1300.0 m², name La Plaza Inn, sources ['OpenStreetMap', 'Microsoft ML Buildings']. point-in score90 named La Plaza Inn.
Anchor = footprint ring vertex-mean (-104.78191766923077, 37.62365857692308), never the NRHP point [-104.78172999999998, 37.62357000000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 54.1×32.0 m block on footprint axes (u at 23.2°,
   front at +v), flat roof, eave 10.0 m / total 10.8 m.
2. Openings/features: 8 front bays, 3 floor(s), features: parapet canopy.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.78, 0.68, 0.55, 1] roof [0.25, 0.24, 0.26, 1],
   texture stucco/brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 100011000 Oxford Hotel

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. No NPS photos (not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/2.5/2.5/2.5/2.5 = 2.50
Verdict: HELD
Largest discrepancy: No digitized nomination; three-story flat-parapet hotel block is inference, and the 54x32m complex/merged footprint is modelled as one undifferentiated slab with sparse windows.
footprintProblem: complex/merged footprint rectangle 1300m2; complex simplified
