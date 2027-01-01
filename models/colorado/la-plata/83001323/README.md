---
nrhp_ref: 83001323
name: Colorado Ute Power Plant
state: colorado
county: la-plata
city: Durango
address: 14th St. and Animas River
gers_id: 862696e6-68c0-43c5-b141-9998e117bb81
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87997765
lat: 37.27879613
eave_height_m: 8.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001323
sculpt: sculpt.py
anchor:
  lon: -107.87997765
  lat: 37.27879613
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006a36ea7c53f85ac0a24621c9aca34240ed9e3c2c54f85ac0f1db6b9ca8a34240595e036c51f85ac075eed176a7a34240a2fc93ae4ff85ac0bd7b3661b1a34240255179854ff85ac05e45eb4db1a342405a7ee02a4ff85ac045871b4bb3a3424001d41e4050f85ac080cddebeb3a342404ecd8a4d50f85ac0c2323674b3a34240beaa0e1453f85ac00f9c33a2b4a34240229bf57354f85ac0070c923eada342406a36ea7c53f85ac0a24621c9aca34240
  bbox:
  - -107.8801546
  - 37.2785481
  - -107.879832
  - 37.27895
publishable: false
footprint_problem: footprint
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

# 83001323 — Colorado Ute Power Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Two-story Mission Style power plant, stepped gable north flanked by bell tower to ridge height + smaller tower, pyramidal tower roof/finial, 3 arched windows each tower side, stucco masonry, rectilinear windows; boundary 132x108ft. Photo 1 viewed: stepped parapet + towers.

## Match decision

Chosen GERS `862696e6-68c0-43c5-b141-9998e117bb81` v3, score 19.7, dist 20.3 m,
area 786.5 m², name The Powerhouse Science Centre, sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 20.3m assumptive named Powerhouse Science Centre.
Anchor = footprint ring vertex-mean (-107.87997765, 37.27879613), never the NRHP point [-107.88031606399994, 37.27893254500003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.6×42.3 m block on footprint axes (u at 163.4°,
   front at +v), gable_v roof, eave 8.5 m / total 11.0 m.
2. Openings/features: 5 front bays, 2 floor(s), features: tower arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.62, 0.36, 0.28, 1],
   texture stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 83001323 Colorado Ute Power Plant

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
Largest discrepancy: Stepped Mission gable and flanking bell towers with pyramidal roofs/finials that define the north facade are reduced to a tiny fragment at one end; dominant plain red gable roof contradicts parapet-front reading.
footprintProblem: footprint 786m2 vs boundary 1323m2, plant only
