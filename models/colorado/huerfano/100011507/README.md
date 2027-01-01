---
nrhp_ref: 100011507
name: Walsenburg Mercantile
state: colorado
county: huerfano
city: Walsenburg
address: 408 Russell Avenue
gers_id: b3e26910-cf5a-4b88-a0ad-b8c2a2c9a9a0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.779951625
lat: 37.62594505
eave_height_m: 7.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011507
sculpt: sculpt.py
anchor:
  lon: -104.779951625
  lat: 37.62594505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cac0a673ea315ac06f34362a26d0424027a3ca30ee315ac02f3773a323d042407c968c08eb315ac0536639bf17d04240dddbe33be7315ac0b7ddba511ad04240cac0a673ea315ac06f34362a26d04240
  bbox:
  - -104.780163
  - 37.6257247
  - -104.7797384
  - 37.6261647
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011507 — Walsenburg Mercantile

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): no digitized nomination; inferred form; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (none (not digitized))

Nomination not digitized. Walsenburg Mercantile named point-in 964m2 22.2x43.6m. Two-story mercantile flat parapet INFERENCE.

## Match decision

Chosen GERS `b3e26910-cf5a-4b88-a0ad-b8c2a2c9a9a0` v2, score 115.0, dist 0.0 m,
area 963.9 m², name Walsenburg Mercantile, sources ['OpenStreetMap', 'Microsoft ML Buildings']. point-in+name score115.
Anchor = footprint ring vertex-mean (-104.779951625, 37.62594505), never the NRHP point [-104.77998999999994, 37.625950000000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.6×22.2 m block on footprint axes (u at 113.0°,
   front at +v), flat roof, eave 7.2 m / total 8.0 m.
2. Openings/features: 5 front bays, 2 floor(s), features: parapet canopy.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.25, 0.24, 0.26, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 100011507 Walsenburg Mercantile

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. No NPS photos (not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/2.5/2.5/2.5/3.5 = 2.70
Verdict: HELD
Largest discrepancy: No digitized nomination; two-story mercantile flat-parapet form, bays and brick palette are inference from name/footprint only, unverifiable against text/photos.
footprintProblem: none known; named point-in 964m2, form unverified
