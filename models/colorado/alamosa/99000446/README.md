---
nrhp_ref: 99000446
name: American National Bank Building
state: colorado
county: alamosa
city: Alamosa
address: 500 State Ave.
gers_id: 97e6b56c-f259-4589-9841-d57a7f323d34
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.8651603
lat: 37.468035959999995
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000446.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000446.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000446
sculpt: sculpt.py
anchor:
  lon: -105.8651603
  lat: 37.468035959999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000003c061a225d775ac01822a7afe7bb4240a1b71dbf5c775ac0efa2f9ade7bb4240b9f9ebba5c775ac0ca085ee3e9bb4240f804e4a661775ac0a6bcb1fbe9bb4240aa2281ab61775ac0cb564dc6e7bb42403c061a225d775ac01822a7afe7bb4240
  bbox:
  - -105.8653363
  - 37.4680078
  - -105.8650348
  - 37.4680781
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

# 99000446 — American National Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1909 Italian Renaissance arcaded-block bank 25x75ft full two stories flat rubber roof stepped parapet metal cornice, pressed white brick west/north red south/east, arched recessed windows/doors transoms sandstone sills. Photo 1 viewed: white arched bank front.

## Match decision

Chosen GERS `97e6b56c-f259-4589-9841-d57a7f323d34` v1, score 90.0, dist 0.0 m,
area 198.8 m², name Revitalize Medical Spa, sources ['OpenStreetMap']. point-in score90.
Anchor = footprint ring vertex-mean (-105.8651603, 37.468035959999995), never the NRHP point [-105.86530935199994, 37.46801509100004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.5×26.6 m block on footprint axes (u at 179.3°,
   front at +v), flat roof, eave 7.8 m / total 8.6 m.
2. Openings/features: 3 front bays, 2 floor(s), features: parapet arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.88, 0.82, 0.72, 1] roof [0.45, 0.22, 0.18, 1],
   texture white/red brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 99000446 American National Bank Building

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Arcaded Italian Renaissance front with stepped parapet/metal cornice and pressed-white-brick contrast simplified; arched bays partly present but front hierarchy is compressed at the narrow end.
footprintProblem: footprint 26.6x7.5m vs text 22.9x7.6m close
