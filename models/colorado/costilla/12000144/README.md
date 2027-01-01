---
nrhp_ref: 12000144
name: Iglesia de San Francisco de Assisi
state: colorado
county: costilla
city: San Francisco
address: 23531 Cty. Rd. J.2
gers_id: 53667131-f4ae-408f-abfa-2b2a4368e956
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.3493159
lat: 37.10243415
eave_height_m: 5.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000144
sculpt: sculpt.py
anchor:
  lon: -105.3493159
  lat: 37.10243415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007311df8959565ac00163224a208d4240f517d57d5b565ac031fb2b1a218d4240122b48d85c565ac059dbb9d5188d4240902452e45a565ac02943b005188d42407311df8959565ac00163224a208d4240
  bbox:
  - -105.3494168
  - 37.1022956
  - -105.349215
  - 37.1025727
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000144 — Iglesia de San Francisco de Assisi

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; text-only, dual towers simplified to main tower + secondary. No judge scores claimed; awaiting independent judge.

## Evidence (text-only)

1950s cinder-block church 32-6x95ft white stucco, south main entrance 7 concrete stairs recessed compass-head double doors, dual bell towers larger SW corner over entrance, Iberian/Mediterranean detailing. Photos not digitized.

## Match decision

Chosen GERS `53667131-f4ae-408f-abfa-2b2a4368e956` v4, score 90.0, dist 0.0 m,
area 316.7 m², name None, sources ['Microsoft ML Buildings']. point-in score90.
Anchor = footprint ring vertex-mean (-105.3493159, 37.10243415), never the NRHP point [-105.34935371999995, 37.10240559600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.9×28.9 m block on footprint axes (u at 165.3°,
   front at +v), gable_v roof, eave 5.5 m / total 9.5 m.
2. Openings/features: 3 front bays, 1 floor(s), features: tower cross arch steps.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.25, 0.24, 0.26, 1],
   texture concrete block/stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 12000144 Iglesia de San Francisco de Assisi

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Text-only; photos not digitized.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Dual bell towers (larger SW over entrance) simplified to one main tower fragment; 7-stair recessed compass-head entry and Iberian detailing not legible, though long white nave dims are close.
footprintProblem: footprint 28.9x10.9m vs text 29x9.9m close
