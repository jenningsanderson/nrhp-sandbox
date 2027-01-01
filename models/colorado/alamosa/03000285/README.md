---
nrhp_ref: 03000285
name: St. Thomas Episcopal Church
state: colorado
county: alamosa
city: Alamosa
address: 607 Fourth St.
gers_id: 92929703-90d9-4231-9cb0-8eae567eabef
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.86614372857143
lat: 37.46956288571429
eave_height_m: 6.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000285
sculpt: sculpt.py
anchor:
  lon: -105.86614372857143
  lat: 37.46956288571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000008cf50d4c6e775ac07756c15e17bc42404b34924e6e775ac0838eb16e17bc4240a44ee5596e775ac06e9516e41dbc42404b4b9b606e775ac0e3b9089d21bc4240f0cb4f6070775ac07e7ece9321bc4240d256804a70775ac0cba20b4515bc42402dd6cb4a6e775ac09c1e6f4d15bc42408cf50d4c6e775ac07756c15e17bc4240
  bbox:
  - -105.8662339
  - 37.4693991
  - -105.8661067
  - 37.4697758
publishable: false
footprint_problem: two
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

# 03000285 — St. Thomas Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; complex two sections, one modelled. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Mission Revival tan stucco church+parish hall, 2 gabled front sections curvilinear parapets reddish coping semicircular openings, parish hall 95x51ft elongated, sanctuary set back, gated entry wall. Photo 1 viewed: Mission gable front arched windows. Modelled nearest elongated section only.

## Match decision

Chosen GERS `92929703-90d9-4231-9cb0-8eae567eabef` v2, score 28.9, dist 11.1 m,
area 449.9 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 11.1m assumptive; 2nd 16.7m is other section.
Anchor = footprint ring vertex-mean (-105.86614372857143, 37.46956288571429), never the NRHP point [-105.86635506099998, 37.469458590000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.8×41.5 m block on footprint axes (u at 0.6°,
   front at +v), gable_v roof, eave 6.0 m / total 8.0 m.
2. Openings/features: 3 front bays, 1 floor(s), features: parapet arch cross.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.78, 0.68, 0.55, 1] roof [0.62, 0.36, 0.28, 1],
   texture stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 03000285 St. Thomas Episcopal Church

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Curvilinear Mission parapet gable fronts with cross/semicircular openings absent; only one elongated section modelled as a long red-roof shed, second section/parish hall and gated wall omitted.
footprintProblem: two adjacent elongated footprints; second section unmodelled
