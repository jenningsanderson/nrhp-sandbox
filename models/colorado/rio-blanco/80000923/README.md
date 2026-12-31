---
nrhp_ref: '80000923'
name: Hotel Meeker
state: colorado
county: rio-blanco
city: Meeker
address: 560 Main St.
gers_id: 9f78b16b-d451-4fd2-b96d-cfa2d66be977
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.91282570000001
lat: 40.0371481
eave_height_m: 8.0
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000923
sculpt: sculpt.py
anchor:
  lon: -107.91282570000001
  lat: 40.0371481
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000425c397b67fa5ac0feb8fdf2c904444076525f9676fa5ac0cb13083bc5044440959f54fb74fa5ac04818062cb9044440f6436cb070fa5ac0a7ecf483ba04444061e0b9f770fa5ac08e5c37a5bc044440d68ba19c68fa5ac0da91ea3bbf044440c520b07268fa5ac0bdac8905be044440508c2c9963fa5ac02dec6987bf04444085b35bcb64fa5ac0cf68ab92c8044440d7bfeb3367fa5ac01749bbd1c7044440425c397b67fa5ac0feb8fdf2c9044440
  bbox:
  - -107.913488
  - 40.036901
  - -107.912329
  - 40.037413
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 1.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000923 — Hotel Meeker

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged oversize footprint, historic block placement approximate within it. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Two-story brick stretcher bond, altered with two wings added; main/north facade central core recessed ~5ft for balcony extending across, elaborate corbeled brick cornice, flat roof; fan-type lights, central doorway, two windows each side, 1/1 sash above, lettered sign arched cornice centrepiece (lettering not modelled); wing first floors storefront-like, second double-hung 1/1 with brick stringcourse segmental arch each window, round archivolt central door; thirty guest rooms second floor.

## Match decision

Chosen GERS `9f78b16b-d451-4fd2-b96d-cfa2d66be977` v2, score 90.0, dist 0.0 m,
area 3384.0 m², sources OpenStreetMap, Microsoft ML Buildings. point-in-footprint score90 but area3384m2 93x41.5m huge merged modern hotel complex; identity certain, historic block modelled at footprint centre-north, footprint_problem merged/oversize.
Anchor = footprint ring vertex-mean (-107.91282570000001, 40.0371481), never the NRHP point
(-107.91301215399994, 40.03725872700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.0×19.0 m block on footprint axes (u at -11°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 8.0 m / total 8.7 m from nomination form and photo proportion.
Wall [0.62, 0.32, 0.24, 1] roof [0.34, 0.32, 0.3, 1] accent [0.88, 0.83, 0.72, 1] texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 80000923 Hotel Meeker (rio-blanco, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2.5/2/1.5/3.5/2 = 2.30
Verdict: HELD
Largest discrepancy: Recessed central balcony across north facade, corbeled cornice, arched storefronts and dense 1/1 bays in photo are missing; model is a plain flat-roof slab with sparse windows.
footprintProblem: merged

Footprint 3384m2 merged modern complex, historic block placement approximate. Brick palette correct.
