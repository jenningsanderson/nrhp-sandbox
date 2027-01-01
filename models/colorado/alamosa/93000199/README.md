---
nrhp_ref: 93000199
name: Zapata Ranch Headquarters
state: colorado
county: alamosa
city: Mosca
address: 5303 CO 150
gers_id: 23e05d9e-23a6-4a53-96d6-2bf8780abb95
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.59299788333334
lat: 37.652692800000004
eave_height_m: 5.5
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000199
sculpt: sculpt.py
anchor:
  lon: -105.59299788333334
  lat: 37.652692800000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001296c2cdf3655ac0ca90bea48cd34240772a85e5f4655ac00831e1e187d342405a76d20cf3655ac03e78edd286d342403d354d8ef1655ac00b3895568dd3424059e6632df4655ac07b7775d88ed34240dcf29194f4655ac07017ab178dd342401296c2cdf3655ac0ca90bea48cd34240
  bbox:
  - -105.5930723
  - 37.652552
  - -105.5928684
  - 37.6527968
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000199 — Zapata Ranch Headquarters

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; complex identity assumptive. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Zapata Ranch HQ log buildings large notched logs chinking; main rectangular log building 58.5x20.5ft shed addition back enclosed entry porch concrete foundation low-pitch gable asphalt roof west front centered door paired 4/4 windows. Photo 1 viewed: ranch grove/road, building obscured. Complex 6 buildings, nearest footprint modelled.

## Match decision

Chosen GERS `23e05d9e-23a6-4a53-96d6-2bf8780abb95` v1, score 29.0, dist 11.0 m,
area 276.2 m², name None, sources ['Microsoft ML Buildings']. nearest 11m assumptive.
Anchor = footprint ring vertex-mean (-105.59299788333334, 37.652692800000004), never the NRHP point [-105.59317429999999, 37.652767288000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.4×15.0 m block on footprint axes (u at 70.2°,
   front at +v), gable_u roof, eave 5.5 m / total 7.5 m.
2. Openings/features: 5 front bays, 1 floor(s), features: porch chimney.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.33, 0.24, 1] roof [0.25, 0.24, 0.26, 1],
   texture log. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 93000199 Zapata Ranch Headquarters

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed (building obscured by grove).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/2.5/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Complex identity assumptive and footprint merged/oversize vs main log building; notched-log/chinking construction, enclosed entry porch and paired windows not legible, other 5 buildings omitted.
footprintProblem: footprint 276m2 vs main bldg 111m2 merged/complex
