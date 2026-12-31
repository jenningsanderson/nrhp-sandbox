---
nrhp_ref: 75000503
name: La Jara Depot
state: colorado
county: conejos
city: La Jara
address: Broadway and Main Sts.
gers_id: f4933c8b-6827-41db-bc0f-7cd12013b41b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.96061595
lat: 37.2753074
eave_height_m: 6.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000503
sculpt: sculpt.py
anchor:
  lon: -105.96061595
  lat: 37.2753074
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f619e3a7b7d5ac008556af640a342402c77b00f7c7d5ac0537b6c263aa342408c40063c7a7d5ac0bf034d9539a34240e02af466797d5ac074dd4a6540a342407f619e3a7b7d5ac008556af640a34240
  bbox:
  - -105.9606971
  - 37.2751948
  - -105.9605348
  - 37.27542
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000503 — La Jara Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; text extraction partly contaminated, photo+form used. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Prairie-influenced depot: 2-story south end symmetrical porticos at SE/SW corners, stucco/stone veneer, hip roofs long 4ft eave projections, central chimney, large double-hung windows, low stone base band. Photo 1 viewed: long low hip-roof depot, 2-story end.

## Match decision

Chosen GERS `f4933c8b-6827-41db-bc0f-7cd12013b41b` v2, score 24.7, dist 15.3 m,
area 236.7 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 15.3m assumptive.
Anchor = footprint ring vertex-mean (-105.96061595, 37.2753074), never the NRHP point [-105.96039490599998, 37.275256014000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.4×10.1 m block on footprint axes (u at 78.9°,
   front at +v), hip roof, eave 6.8 m / total 8.6 m.
2. Openings/features: 5 front bays, 2 floor(s), features: porch chimney.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.78, 0.68, 0.55, 1] roof [0.25, 0.24, 0.26, 1],
   texture stucco/stone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 75000503 La Jara Depot

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Two-story south end with symmetrical SE/SW porticos/observation platform and long 4-ft eave hip roofs not legible; model reads as uniform long 2-story hip block with sparse windows.
footprintProblem: none known
