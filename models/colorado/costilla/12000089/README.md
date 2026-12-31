---
nrhp_ref: 12000089
name: Iglesia de la Inmaculada Concepcion
state: colorado
county: costilla
city: Charma
address: 21529 Cty. Rd. P.6
gers_id: 1bad19b8-8ce2-4f97-b0da-8276fada175f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.3820065125
lat: 37.16332195
eave_height_m: 5.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000089
sculpt: sculpt.py
anchor:
  lon: -105.3820065125
  lat: 37.16332195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e810dd5875585ac05bd5ed47e594424024a82be972585ac0d21ff532e5944240074a65e572585ac0a810d951e69442403231a71570585ac0cc5c8539e6944240cdf56c0c70585ac04d77e805e994424030c912e772585ac0beea121fe9944240136b4ce372585ac0ca92944fea9442407db9aa4775585ac0be88b663ea944240e810dd5875585ac05bd5ed47e5944240
  bbox:
  - -105.3821623
  - 37.1632446
  - -105.3818389
  - 37.163403
publishable: false
footprint_problem: cruciform
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000089 — Iglesia de la Inmaculada Concepcion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; cruciform simplified, text-only. No judge scores claimed; awaiting independent judge.

## Evidence (text-only)

1938 cruciform Territorial adobe church cross-gable roof, eastern nave entrance transept west, 1-story hip additions NW/SW, adobe stucco walls asphalt shingles, central entry tower cupola square base arched louvers hexagonal belfry pyramidal roof, arched stained-glass nave windows. Photos not digitized.

## Match decision

Chosen GERS `1bad19b8-8ce2-4f97-b0da-8276fada175f` v4, score 37.6, dist 2.4 m,
area 372.0 m², name None, sources ['Microsoft ML Buildings']. dist2.4m score37.6.
Anchor = footprint ring vertex-mean (-105.3820065125, 37.16332195), never the NRHP point [-105.38192598499995, 37.16338426200008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.2×28.4 m block on footprint axes (u at 88.8°,
   front at +v), gable_v roof, eave 5.5 m / total 10.5 m.
2. Openings/features: 3 front bays, 1 floor(s), features: tower cross arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.25, 0.24, 0.26, 1],
   texture adobe/stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 12000089 Iglesia de la Inmaculada Concepcion

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Text-only; photos not digitized.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Cruciform cross-gable plan with transept and hip additions flattened to a rectangle; central entry tower cupola (square base, arched louvers, hexagonal belfry, pyramidal roof) is a stubby block behind the roof.
footprintProblem: cruciform footprint rectangle
