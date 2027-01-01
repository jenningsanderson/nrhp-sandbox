---
nrhp_ref: 95000782
name: Monte Vista Library
state: colorado
county: rio-grande
city: Monte Vista
address: 110 Jefferson St.
gers_id: ec79cfdf-0aaa-4830-9803-13aa9188f3be
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.14515231666667
lat: 37.580231766666664
eave_height_m: 3.6
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000782
sculpt: sculpt.py
anchor:
  lon: -106.14515231666667
  lat: 37.580231766666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000753117024a895ac09a16067646ca4240807d74ea4a895ac07de9edcf45ca4240f8544e7b4a895ac0f5673f5244ca4240818010244a895ac0070143a044ca424045ad7a0a4a895ac0a76ed34444ca4240bd56427749895ac04ef5bfb744ca4240753117024a895ac09a16067646ca4240
  bbox:
  - -106.1451975
  - 37.5802084
  - -106.145109
  - 37.5802753
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000782 — Monte Vista Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; lettering not modelled. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

One-story quarry-faced pink rhyolite stone library 16x22ft flat asphalt roof sloping rear, small stone chimney NE corner, central entrance wood LIBRARY sign (lettering not modelled), flower boxes under windows, regularly coursed stone. Photo 1 viewed: tiny stone library.

## Match decision

Chosen GERS `ec79cfdf-0aaa-4830-9803-13aa9188f3be` v1, score 28.8, dist 11.2 m,
area 33.7 m², name None, sources ['OpenStreetMap']. REJECT nearest Carnegie footprint 488m2; 2nd 33.7m2 dist11.2m dims match text exactly.
Anchor = footprint ring vertex-mean (-106.14515231666667, 37.580231766666664), never the NRHP point [-106.14510114699999, 37.58011298200006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.7×5.5 m block on footprint axes (u at 114.9°,
   front at +v), flat roof, eave 3.6 m / total 4.2 m.
2. Openings/features: 3 front bays, 1 floor(s), features: parapet chimney steps.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.72, 0.66, 0.58, 1] roof [0.25, 0.24, 0.26, 1],
   texture rhyolite stone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 95000782 Monte Vista Library

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed; lettering not modelled.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Tiny stone library massing/footprint read well, but chimney is oversized, flat sloping roof/parapet and central entrance with flower boxes/LIBRARY sign are not legible in render.
footprintProblem: none; footprint 33.7m2 6.7x5.5m vs text 6.7x4.9m
