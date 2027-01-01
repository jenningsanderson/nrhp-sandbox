---
nrhp_ref: '82002939'
name: Nelson, Perry, House
state: minnesota
county: dodge
city: West Concord
address: Co. Hwy. 22
gers_id: 6d02ba47-5cf3-4fba-88cb-02b64d4414b3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.80508433
lat: 44.138637
eave_height_m: 6.8
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002939
sculpt: sculpt.py
anchor:
  lon: -92.80508433
  lat: 44.138637
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002079e750863357c03718eab0c21146402079e750863357c0daab8f87be114640f0a65b76883357c0daab8f87be114640f0a65b76883357c0e8c1dd59bb11464027840eba843357c0e8c1dd59bb11464027840eba843357c03718eab0c21146402079e750863357c03718eab0c2114640
  bbox:
  - -92.805204
  - 44.13853
  - -92.804976
  - 44.138754
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002939 — Nelson, Perry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Italianate stone house: long rectangle with short south (front) wing, low hip roof/cornice extending east from wing to form porch (altered), random-range dressed ashlar with margin draft on west/south/east and rock-faced north, 6-over-6 sash in rectangular openings with heavy lintels and shutters, long wood/stone wing north; photos show two-story stone block, bracketed eaves, porch with balcony above.

## Match decision

Chosen GERS `6d02ba47-5cf3-4fba-88cb-02b64d4414b3` v4, score 32.4, dist 7.6 m,
area 305.9 m², margin 32.4 over next candidate, sources ['Microsoft ML Buildings'],
evidence ['dist 7.6m']. Anchor = footprint ring vertex-mean
(-92.80508433, 44.13863700), never the NRHP point (-92.80516793299995, 44.138751597000066).
Identity confidence / flags: identity_held assumptive nearest (score<34, dist 7.6m); awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 6.8 m / total 8.3 m from nomination form and photo
proportion. Palette wall [0.72, 0.63, 0.5, 1], roof [0.42, 0.4, 0.38, 1], accent/trim [0.25, 0.3, 0.28, 1],
texture stone. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 82002939

Scores: 2/3/3/4/2 = 2.8
Verdict: HELD
Largest discrepancy: long rectangle with short south wing and long north wing is flattened into one large rectangular block
footprintProblem: wrong-shape

Section 7/photos: Italianate stone house, long rectangle with short south/front wing, low hip roof/cornice extending east to porch (altered, balcony above), random-range ashlar, bracketed eaves, 6-over-6 sash with heavy lintels/shutters, long wood/stone north wing. Model has stone texture, hip roof, porch columns/balcony rail, brackets, regular sash and chimneys, but single 18x25m block erases wing plan and porch/balcony relationship; shutters/lintels weak. Identity assumptive nearest score 32.4/dist 7.6m; nomination file also carries a 1988 removed/delisted note—coordinator should verify status. Footprint 305.9m2 rectangle does not match winged plan. Regression/detail: windows regular, porch present, chimneys plausible but not clearly documented in viewed photos.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
