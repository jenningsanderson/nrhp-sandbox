---
nrhp_ref: 07000696
name: Rankin Presbyterian Church
state: colorado
county: morgan
city: Brush
address: 420 Clayton St.
gers_id: 0f52048f-ce10-4f12-ad4e-c1cfd6b62fa4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.62363716153847
lat: 40.2581511
eave_height_m: 7.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000696.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000696.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000696
sculpt: sculpt.py
anchor:
  lon: -103.62363716153847
  lat: 40.2581511
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b7973446ebe759c0ad52d55f0a214440b0d12813ede759c0b357c4550a21444022174108ede759c027af84a405214440caac399be9e759c0f125f9b605214440c4a74aa5e9e759c0d1706f230a214440725303cde7e759c0cb6b802d0a214440fbf1f2cfe7e759c0f488d1730b21444013c42fabe6e759c09b85877a0b214440bac0e5b1e6e759c06466553a0e214440003961c2e8e759c040ec962e0e214440f4177ac4e8e759c075b7a1180f2144407cf2b050ebe759c028be350b0f214440b7973446ebe759c0ad52d55f0a214440
  bbox:
  - -103.6238449
  - 40.2579847
  - -103.6234539
  - 40.2582732
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000696 — Rankin Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; oversize footprint 617m2 vs text 348m2, additions merged. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Red brick church irregular approx 75x50ft, steep cross-gable grey asphalt roof, 2-story square bell tower crenellated sandstone coping lancets, Tudor-arch stained glass, gabled entry porch stickwork. Photo1 viewed. Footprint includes additions.

## Match decision

Chosen GERS `0f52048f-ce10-4f12-ad4e-c1cfd6b62fa4` v4, candidate #0, score 37.7, dist 2.3 m,
area 617.1 m², name None, sources ['Microsoft ML Buildings'], evidence ['dist 2.3m'].
Footprint problem: oversize footprint 617m2 vs text 348m2, additions merged.
Anchor = footprint ring vertex-mean (-103.62363716153847, 40.2581511), never the NRHP point [-103.62357607199999, 40.25829372600003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.9×15.2 m block on footprint axes (u at 40.3°,
   front at +v), gable roof, eave 7.8 m / total 11.8 m.
2. Openings/features: 3 front bays, 1 floor(s), gothic windows, central door;
   features: tower,porch,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.52, 0.25, 0.19, 1] roof [0.4, 0.4, 0.42, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 07000696 Rankin Presbyterian Church

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 2 (mean 2.70)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: large Tudor-arch stained-glass window, gabled stickwork entry porch and crenellated bell tower weak/absent; footprint oversize with additions merged
footprintProblem: too-big
