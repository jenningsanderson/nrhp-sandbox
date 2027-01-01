---
nrhp_ref: 86002950
name: Francisco Plaza
state: colorado
county: huerfano
city: Le Veta
address: 312 S. Main St.
gers_id: 89f71dc3-9e7a-49a0-8659-2882d04d8da6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.00968699
lat: 37.507602320000004
eave_height_m: 3.8
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002950
sculpt: sculpt.py
anchor:
  lon: -105.00968699
  lat: 37.507602320000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000382394089e405ac02d3b6986f9c0424013109370a1405ac06e10525cfac042404e113baea1405ac0ab6285b6f7c04240077f1a52a0405ac02856574ff7c04240383701e19e405ac0940c4ae2f6c04240fdaebe709d405ac0ffc23c75f6c042400fa782409d405ac07b7c8c03f9c042406277cb1f9d405ac04a20cabcfac04240b65e1d119d405ac07fbdc282fbc04240e5f626e19d405ac01ab09a9dfbc04240382394089e405ac02d3b6986f9c04240
  bbox:
  - -105.0098682
  - 37.5075213
  - -105.0095866
  - 37.5076787
publishable: false
footprint_problem: shared
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002950 — Francisco Plaza

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; complex - east wing only, west wing/courtyard omitted. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Francisco Plaza: two historic adobe structures U-shape around courtyard, originally 100ft square, adobe bricks 18-24in, flat dirt roof on vigas later gabled (NE/NW sections), Territorial style. Modelled: Fort East Wing only (point-in footprint); West Wing + courtyard not modelled. Photo 1 viewed: low adobe wings under trees.

## Match decision

Chosen GERS `89f71dc3-9e7a-49a0-8659-2882d04d8da6` v1, score 90.0, dist 0.0 m,
area 249.6 m², name Fort East Wing, sources ['OpenStreetMap']. point-in Fort East Wing score90; West Wing 14.1m noted not modelled.
Anchor = footprint ring vertex-mean (-105.00968699, 37.507602320000004), never the NRHP point [-105.00971710899995, 37.50761113400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.4×13.6 m block on footprint axes (u at 173.2°,
   front at +v), gable_u roof, eave 3.8 m / total 5.6 m.
2. Openings/features: 4 front bays, 1 floor(s), features: porch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.82, 0.72, 0.58, 1] roof [0.25, 0.24, 0.26, 1],
   texture adobe. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 86002950 Francisco Plaza

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed (west wing under trees).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Only east wing modelled as a gable-roofed block with floating porch slabs; U-shaped adobe plaza around courtyard (west wing + courtyard) that defines the property is absent.
footprintProblem: shared complex; single-wing footprint, west wing/courtyard omitted
