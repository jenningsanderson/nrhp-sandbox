---
nrhp_ref: 93001376
name: Lamme Hospital
state: colorado
county: huerfano
city: La Veta
address: 314 S. Main St.
gers_id: 8ad90918-04ec-4019-a3f9-078e9b1046c8
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.00937510714286
lat: 37.507282
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001376
sculpt: sculpt.py
anchor:
  lon: -105.00937510714286
  lat: 37.507282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000db8bc3f498405ac0c0e556adf1c042406fe6a1009b405ac0a8a388b1f1c04240b1a71dfe9a405ac05ccaf962efc0424081542f649a405ac0740cc85eefc04240f8b53f619a405ac0f1d187d3eec042404698a25c9a405ac0744012f6edc04240ce61084a9b405ac0c83e6df9edc042408da08c4c9b405ac07c65deaaebc04240b23a281799405ac01c2f9397ebc042407079ac1999405ac0f8f65388ecc0424083a5ba8097405ac0f8f65388ecc04240be61478897405ac03e6fcf98eec042402fbe688f97405ac07f86376bf0c042409aca47f798405ac097c80567f0c04240db8bc3f498405ac0c0e556adf1c04240
  bbox:
  - -105.0094787
  - 37.5071897
  - -105.009247
  - 37.5073759
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001376 — Lamme Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; rear garage/cottage excluded. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1909 two-and-half-story Eclectic/Foursquare local sandstone hospital, rectangular symmetrical plan, hipped asphalt roof, gabled dormers fishscale shingles front/sides, 1911 front porch wood cornice/posts on cut-stone base, battered porch posts. Photo 1 viewed: stone house, full porch, dormers.

## Match decision

Chosen GERS `8ad90918-04ec-4019-a3f9-078e9b1046c8` v3, score 39.6, dist 0.4 m,
area 321.0 m², name 1899 Bed & Breakfast Inn, sources ['OpenStreetMap', 'Microsoft ML Buildings']. dist0.4m score39.6 named B&B (current use).
Anchor = footprint ring vertex-mean (-105.00937510714286, 37.507282), never the NRHP point [-105.00926449099995, 37.50734076200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.5×20.4 m block on footprint axes (u at 89.6°,
   front at +v), hip roof, eave 7.0 m / total 9.6 m.
2. Openings/features: 3 front bays, 2 floor(s), features: porch dormer.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.72, 0.66, 0.58, 1] roof [0.25, 0.24, 0.26, 1],
   texture sandstone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 93001376 Lamme Hospital

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Front porch with cornice/posts on cut-stone base and prominent gabled fishscale dormers in photo are not legible (one tiny dormer fragment); square hip-roof block reads generic Foursquare.
footprintProblem: none known; rear garage/cottage excluded
