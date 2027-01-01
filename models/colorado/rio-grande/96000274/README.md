---
nrhp_ref: 96000274
name: Central School Auditorium and Gymnasium
state: colorado
county: rio-grande
city: Monte Vista
address: 612 First Ave.
gers_id: 7fd698e0-c525-4f19-ba48-727560d7a8e9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.150363528
lat: 37.579522736
eave_height_m: 8.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000274
sculpt: sculpt.py
anchor:
  lon: -106.150363528
  lat: 37.579522736
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000070951bea0895ac0b01d8cd827ca42403da9e5bda0895ac02107808527ca4240274badf79b895ac0b0c1679027ca424004e8f7fd9b895ac01818c3e62dca4240da379c9e9c895ac08358ece52dca4240eb747ba49c895ac09e87c90a34ca42407a5d75d39c895ac09e87c90a34ca4240b5ff5c8f9d895ac074081c0934ca4240bb8e82f19d895ac08ca60e4d34ca4240bb2fc26f9e895ac06227614b34ca4240854776009f895ac0cd678a4a34ca424085a39a489f895ac08c4aea0434ca4240a831c62ca0895ac0ce0b660234ca424055336b29a0895ac0a60ef27a30ca424096f4e626a0895ac042695ec42dca424055d4aaa7a0895ac018eab0c22dca42402b55fda5a0895ac08a63134f2cca4240f5e27acaa0895ac08a63134f2cca42406023a4c9a0895ac0f0b8f2a32bca4240300f99f2a1895ac0317a6ea12bca424072d014f0a1895ac0f75388ec28ca4240247b849aa1895ac08c135fed28ca4240c55b4299a1895ac0f2de07d627ca4240908d9b75a1895ac0f2de07d627ca42407e0ba139a1895ac0869eded627ca4240070951bea0895ac0b01d8cd827ca4240
  bbox:
  - -106.1505095
  - 37.5793311
  - -106.1501445
  - 37.5797211
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000274 — Central School Auditorium and Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1938 Mission/Spanish Colonial Revival auditorium/gym 15017 sq ft faces north, vitrified red brick, multiple roofs behind 2ft parapet angled coping, buttressing curvilinear parapets round window, recessed multi-light bays, 3-bay north front central projecting entrance buttresses curvilinear parapet canopy 7 steps 3 doors. Photo 1 viewed (distant).

## Match decision

Chosen GERS `7fd698e0-c525-4f19-ba48-727560d7a8e9` v2, score 90.0, dist 0.0 m,
area 1027.5 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. point-in score90.
Anchor = footprint ring vertex-mean (-106.150363528, 37.579522736), never the NRHP point [-106.15029881499999, 37.57934144500007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.0×32.1 m block on footprint axes (u at 90.3°,
   front at +v), flat roof, eave 8.0 m / total 9.2 m.
2. Openings/features: 3 front bays, 2 floor(s), features: parapet arch steps.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.25, 0.24, 0.26, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 96000274 Central School Auditorium and Gymnasium

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed (distant).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/2.5/2.5/3.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: Mission/Spanish Revival identity absent: buttressing curvilinear parapets, round window, recessed multi-light bays and 3-bay projecting entrance with canopy/steps lost in a plain 2-story slab.
footprintProblem: complex footprint rectangle
