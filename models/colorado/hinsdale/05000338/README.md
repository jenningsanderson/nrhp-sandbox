---
nrhp_ref: 05000338
name: Debs School
state: colorado
county: hinsdale
city: Pagosa Springs
address: 2783 McManus Rd.
gers_id: 6d30bb7a-b0ee-4e9e-9afc-dfe1cfb1c03b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.162333
lat: 37.437854
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000338
sculpt: sculpt.py
anchor:
  lon: -107.162333
  lat: 37.437854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000144031b264ca5ac03b1bf2cf0cb84240144031b264ca5ac0015130630ab84240cec7b5a162ca5ac0015130630ab84240cec7b5a162ca5ac03b1bf2cf0cb84240144031b264ca5ac03b1bf2cf0cb84240
  bbox:
  - -107.162396
  - 37.437817
  - -107.16227
  - 37.437891
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000338 — Debs School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

One-story front-gabled rectangular 32.5x24.5ft, oriented east-west entrance west to McManus Rd; poured concrete foundation, rock-face ornamental concrete block walls, plain-face block lintels; framed gable ends rolled asphalt, corrugated metal roof slight overhang; small square concrete-block chimney north slope; partial-width porch 15x6ft4 half-hipped corrugated roof, four slender square wood posts concrete slab, shelters entrance + two flanking tall narrow 1/1 double-hung west facade; three similar south, north one tall + two small square fixed, east two small infilled.

## Match decision

Chosen GERS `6d30bb7a-b0ee-4e9e-9afc-dfe1cfb1c03b` v1, score 52.3, dist 12.7 m,
area 91.6 m², sources OpenStreetMap. score52.3 dist12.7m name-sim1.00 Debs School area92m2 11.1x8.2m vs text 9.9x7.5m+porch, margin52.3.
Anchor = footprint ring vertex-mean (-107.162333, 37.437854), never the NRHP point
(-107.16225589599998, 37.43770351500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.9×7.5 m block on footprint axes (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 3.6 m / total 5.6 m from nomination form and photo proportion.
Wall [0.72, 0.68, 0.62, 1] roof [0.45, 0.46, 0.47, 1] accent [0.9, 0.88, 0.82, 1] texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 05000338 Debs School (hinsdale, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2.5/2/2.5/3.5/4 = 2.90
Verdict: HELD
Largest discrepancy: Roof planes overshoot into a large triangular overhang and documented tall narrow windows (west 2 flanking entry, south 3, north 1+2 small) are sparse/misplaced; partial-width half-hip porch barely legible.
footprintProblem: none

NPS photo p1 is a distant landscape view; judged mainly vs Section 7. Footprint 11.1x8.2 vs 9.9x7.5m+porch good, name match. Concrete-block/metal palette plausible. Fix roof geometry and window rhythm.
