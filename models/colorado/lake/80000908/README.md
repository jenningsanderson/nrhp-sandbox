---
nrhp_ref: 80000908
name: Leadville National Fish Hatchery
state: colorado
county: lake
city: Leadville
address: W of Leadville
gers_id: a32dd04c-10f0-4157-8c79-8050cc929b4a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.3922565375
lat: 39.2253410375
eave_height_m: 3.5
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000908.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000908.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000908
sculpt: sculpt.py
anchor:
  lon: -106.3922565375
  lat: 39.2253410375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000064df5f4e1a995ac0a1a014addc9c4340b087403f1d995ac0486fb88fdc9c4340687cba151d995ac041d1e1c6d29c4340feba2e571a995ac0054367e3d29c43400af31e671a995ac03fabcc94d69c43405e3ccd1319995ac08ca438a2d69c43407695a42119995ac0cc8756ddd99c4340760536421a995ac0a80d98d1d99c434064df5f4e1a995ac0a1a014addc9c4340
  bbox:
  - -106.3924101
  - 39.2251824
  - -106.3921556
  - 39.2254845
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000908 — Leadville National Fish Hatchery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive exact-name match, NRHP point 151.8m off. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1890 native red sandstone hatchery one story wood shingle roof (now metal, eyebrow dormers lost), main 100x40.5ft, center front transept 34x16ft rear transept 34x5ft, end bays 14x5.5ft, side walls 11.5ft center 20ft, glass-brick replacement windows. Photo 1 viewed: stone front transept steep gable, arched multi-light window, canopy porch on posts, glass-block windows, long metal roof behind.

## Match decision

Chosen GERS `a32dd04c-10f0-4157-8c79-8050cc929b4a` v2, score 25.0, dist 151.8 m,
area 566 m², sources OpenStreetMap, Microsoft ML Buildings. score25 name-sim1.00 exact 'Leadville National Fish Hatchery' dist151.8m (NRHP point offset), size 33x21.4m converges text 30.5m main + transepts; assumptive name/size match beyond score rule, flagged. Nearest alternatives unnamed smaller rejected.
Anchor = footprint ring vertex-mean (-106.3922565375, 39.2253410375), never the NRHP point
(-106.39073506799997, 39.224468795000064).

## Model / stages / palette / heights

1 long stone main block + center front transept gable; 2 glass-block windows rhythm, arched transept window, door; 3 canopy porch posts, end bays, chimney. Palette red sandstone, metal grey roof.

Heights eave 3.5 m / total 6.1 m: Eave 3.5m (11.5ft text) total 6.1m (20ft center text); transept 7.6m photo.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 80000908 Leadville National Fish Hatchery (lake, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/2.5/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Long stone block, front transept and canopy present, but steep transept gable/arched multi-light window and glass-block rhythm are crude/sparse and roof planes garble.
footprintProblem: too-big

Exact-name match 151.8m from NRHP point; footprint larger than text depth. Red sandstone/metal palette correct.
