---
nrhp_ref: 74000564
name: Warshauer Mansion
state: colorado
county: conejos
city: Antonito
address: 515 River St.
gers_id: e48f783b-3e95-42ad-82a5-5db746d2c739
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.0105742
lat: 37.07632491
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000564
sculpt: sculpt.py
anchor:
  lon: -106.0105742
  lat: 37.07632491
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008aa5924bad805ac0ca0dd0c7c68942407ea1ecd2ab805ac0f48c7dc9c6894240a8209ad4ab805ac0994fb1c5c9894240598b4f01b0805ac08712d2bfc989424070cd1dfdaf805ac02c28b110c289424019326832ad805ac014e6e214c28942404ed2fc31ad805ac07336d373c189424025b5abebab805ac09db58075c18942401994c4edab805ac0ad702601c5894240f5e5bb4aad805ac0ef31a2fec48942408aa5924bad805ac0ca0dd0c7c6894240
  bbox:
  - -106.0107425
  - 37.0762162
  - -106.0104873
  - 37.0764701
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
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

# 74000564 — Warshauer Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Two-story pressed-brick mansion full basement, bellcast gables red tile bargeboards, 5 chimneys, flat lintels, 6-light transoms, second-floor balustrades, brackets/dentils/stringcourse. Photo 1 viewed: large brick house twin front gables, chimneys.

## Match decision

Chosen GERS `e48f783b-3e95-42ad-82a5-5db746d2c739` v4, score 39.0, dist 1.0 m,
area 550.0 m², name None, sources ['Microsoft ML Buildings']. dist1m score39.
Anchor = footprint ring vertex-mean (-106.0105742, 37.07632491), never the NRHP point [-106.01058252999997, 37.07621908900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.0×22.6 m block on footprint axes (u at 90.2°,
   front at +v), gable_u roof, eave 7.2 m / total 10.0 m.
2. Openings/features: 5 front bays, 2 floor(s), features: chimney porch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.62, 0.36, 0.28, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 74000564 Warshauer Mansion

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photos PDF not usable in cache; judged against README Section 7 evidence.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: Twin bellcast front gables with red tile/bargeboards, 5 chimneys, balustrades and bracket/dentil detail absent; model is a broad 2-story block under one oversized red roof plane.
footprintProblem: footprint 550m2 includes grounds/additions rectangle
