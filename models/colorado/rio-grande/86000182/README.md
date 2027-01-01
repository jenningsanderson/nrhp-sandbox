---
nrhp_ref: 86000182
name: US Post Office and Federal Building--Monte Vista Main
state: colorado
county: rio-grande
city: Monte Vista
address: Washington and Second Ave.
gers_id: d6a13774-9721-469f-acfc-8bfa05934577
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.14499920714286
lat: 37.57941088571429
eave_height_m: 8.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000182
sculpt: sculpt.py
anchor:
  lon: -106.14499920714286
  lat: 37.57941088571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000bed87bf145895ac038b3a72e2aca4240538149e045895ac04a52e3ef28ca42409cc3b5da43895ac0b5ee303729ca4240fb100a0044895ac031d692e92bca4240651a4d2e46895ac0b4fc659c2bca424041cea04646895ac0ad1f51572dca42407bc03c644a895ac0ae6708c72cca424093eb014e4a895ac0b4722f302bca4240bcafca854a895ac079b6a2282bca42400a641b5d4a895ac0f76d2d3828ca42400a7b246f4a895ac0392fa93528ca4240bc81b8614a895ac0b66a323e27ca4240e2c5675746895ac0f8e3f6cb27ca4240c495b37746895ac06d3c331c2aca4240bed87bf145895ac038b3a72e2aca4240
  bbox:
  - -106.1451735
  - 37.5793226
  - -106.1447665
  - 37.5795087
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000182 — US Post Office and Federal Building--Monte Vista Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Late Beaux-Arts 2-story rectangular red-brick post office, tile hipped roof, limestone basement, giant-order Ionic colonnade 6 fluted columns front loggia, terracotta entablature/pediment dentils, central loggia projecting wings. Photo 1 viewed: colonnaded brick post office.

## Match decision

Chosen GERS `d6a13774-9721-469f-acfc-8bfa05934577` v4, score 25.2, dist 14.8 m,
area 521.7 m², name None, sources ['Microsoft ML Buildings']. nearest 14.8m assumptive; 1527m2 at26.8m rejected oversize.
Anchor = footprint ring vertex-mean (-106.14499920714286, 37.57941088571429), never the NRHP point [-106.14486088999996, 37.579213992000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.6×18.6 m block on footprint axes (u at 4.9°,
   front at +v), hip roof, eave 8.5 m / total 10.5 m.
2. Openings/features: 6 front bays, 2 floor(s), features: columns steps parapet.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.62, 0.36, 0.28, 1],
   texture brick/terracotta. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 86000182 US Post Office and Federal Building--Monte Vista Main

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photos PDF not usable in cache; judged against README Section 7 evidence.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Giant-order Ionic colonnade (6 fluted columns), front loggia, entablature/pediment and projecting wings not legible in render; tile hip roof over generic 2-story brick block.
footprintProblem: footprint 35.6x18.6m
