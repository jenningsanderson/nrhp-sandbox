---
nrhp_ref: 1310997
name: First Baptist Church
state: colorado
county: alamosa
city: Alamosa
address: 408 State Ave.
gers_id: a0af115e-f26d-4b66-9c86-86d91d65de5a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.865131275
lat: 37.46893515
eave_height_m: 6.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000425
sculpt: sculpt.py
anchor:
  lon: -105.865131275
  lat: 37.46893515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001e0ab0d95b775ac07917395508bc4240eccf8fd060775ac00ea9fd3108bc424004fb54ba60775ac09fd1b1de03bc42401e0ab0d95b775ac09fd1b1de03bc42401e0ab0d95b775ac07917395508bc4240
  bbox:
  - -105.8652841
  - 37.4688681
  - -105.8649811
  - 37.4690043
publishable: false
footprint_problem: irregular
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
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

# 05000425 — First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1908 Queen Anne ornamental concrete-block church white/red-brown trim elongated irregular plan corner tower steeply pitched multi-plane roof, cross-gabled transepts, buttresses, brick rear addition 1933. Photo 1 viewed: white church corner tower pyramidal roof.

## Match decision

Chosen GERS `a0af115e-f26d-4b66-9c86-86d91d65de5a` v3, score 90.0, dist 0.0 m,
area 395.2 m², name Mountain Valley Church, sources ['OpenStreetMap', 'Microsoft ML Buildings']. point-in named Mountain Valley Church score90.
Anchor = footprint ring vertex-mean (-105.865131275, 37.46893515), never the NRHP point [-105.86527492199997, 37.46895274100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.1×26.8 m block on footprint axes (u at 91.0°,
   front at +v), gable_v roof, eave 6.5 m / total 10.5 m.
2. Openings/features: 3 front bays, 1 floor(s), features: tower cross arch buttress.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.45, 0.22, 0.18, 1],
   texture concrete block. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 05000425 First Baptist Church

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Corner tower with steep pyramidal roof/open belfry is a stub behind the roof; cross-gabled transepts, buttresses and irregular Queen Anne plan flattened to a rectangle.
footprintProblem: irregular plan rectangle
