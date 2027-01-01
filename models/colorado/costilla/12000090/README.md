---
nrhp_ref: 12000090
name: Iglesia de San Pedro y San Pablo
state: colorado
county: costilla
city: San Pedro
address: 11423 Cty. Rd. 21
gers_id: 72a7a3fe-294f-4a2c-9637-5f3131221088
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.40183825
lat: 37.16130595
eave_height_m: 5.5
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000090
sculpt: sculpt.py
anchor:
  lon: -105.40183825
  lat: 37.16130595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000677c04a3b7595ac062f3716da8944240b812cb77ba595ac04af3226ea9944240d66df541bb595ac08e84c7c8a394424060747973b8595ac0d003c4c9a2944240ae11c138b8595ac0acb1df6ea494424085b2f0f5b5595ac03b585aa1a39442403e9061bab5595ac02843554ca5944240e4ba29e5b5595ac09fbb6e5ba5944240f0adfebeb5595ac028b3e66ca6944240cce550d0b7595ac06355ce28a7944240677c04a3b7595ac062f3716da8944240
  bbox:
  - -105.4020543
  - 37.1612179
  - -105.4017168
  - 37.1614206
publishable: false
footprint_problem: cruciform
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000090 — Iglesia de San Pedro y San Pablo

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; text-only. No judge scores claimed; awaiting independent judge.

## Evidence (text-only)

1933/41 cruciform adobe church cross-gable, eastern nave entrance transept west hip additions, white stucco blue trim blue standing-seam metal roof, central 2-stage entry tower arched louvers pyramidal roof wood cross, geometric windows. Photos not digitized.

## Match decision

Chosen GERS `72a7a3fe-294f-4a2c-9637-5f3131221088` v4, score 39.6, dist 0.4 m,
area 421.4 m², name None, sources ['Microsoft ML Buildings']. dist0.4m score39.6.
Anchor = footprint ring vertex-mean (-105.40183825, 37.16130595), never the NRHP point [-105.40173766999999, 37.16133565900003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.5×28.1 m block on footprint axes (u at 77.5°,
   front at +v), gable_v roof, eave 5.5 m / total 10.0 m.
2. Openings/features: 3 front bays, 1 floor(s), features: tower cross arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.35, 0.45, 0.62, 1],
   texture adobe/stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 12000090 Iglesia de San Pedro y San Pablo

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Text-only; photos not digitized. Blue standing-seam roof/white stucco palette credited.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/4/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Cruciform plan/transept/hip additions flattened; central 2-stage entry tower with arched louvers and pyramidal roof barely rises above the (correctly blue) roof plane.
footprintProblem: cruciform rectangle
