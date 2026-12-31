---
nrhp_ref: '78000580'
name: Columbia County Courthouse
state: arkansas
county: columbia
city: Magnolia
address: Court Sq.
gers_id: d1d6bf29-32be-4bd5-b577-68364b00d805
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.24090895
lat: 33.26712572
eave_height_m: 8.6
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000580
sculpt: sculpt.py
anchor:
  lon: -93.24090895
  lat: 33.26712572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000e15e99b76a4f57c0d4e242d433a24040aa6d799b6d4f57c0df1a33e433a24040922bab9f6d4f57c099a2b7d331a24040ce435cef6d4f57c058e13bd631a24040aae0a6f56d4f57c08fa449ce2ea2404069da0fc26d4f57c0fae472cd2ea24040519841c66d4f57c00d7041b62ca240402a14330c694f57c0727d699b2ca24040ac962a07694f57c035fd231d2fa24040fac04472684f57c0e2fec8192fa240407d433c6d684f57c0c3c5408d31a240403b511212694f57c016c49b9031a240408933750d694f57c07adff8da33a24040ca4d79196a4f57c08c1cd8e033a24040f3cc261b6a4f57c081fe8c1c33a240404139c0826a4f57c045b8c9a832a24040d53db2b96a4f57c03fe1ecd632a24040e15e99b76a4f57c0d4e242d433a24040
  bbox:
  - -93.2410864
  - 33.2669863
  - -93.2407487
  - 33.2672086
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000580 — Columbia County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; embedded nomination photos viewed where present)

1905 Columbia County Courthouse, Second Renaissance Revival: blond brick, stone detailing, rusticated stone foundation, two apparent storeys separated by cornice, three bays each elevation, north/south inset middle bays with semicircular-arch interior porches and upper galleries, east two-storey pedimented portico (three Roman arches below, Corinthian colonnade + acanthus pediment above), west projecting pedimented centre bay, modillioned/denticulated cornice, interior rotunda (no exterior dome in photos). Section 7 + embedded photos viewed. Photos PDF in cache is an invalid placeholder for this tranche;
evidence is the Text PDF (Section 7 + embedded photo pages). Mapillary not used.

## Match decision

Score 107.3 point-in-footprint, name-sim 0.69 'Columbia County Circuit Clerk', area 672.4m2, margin 82.3. Definite.
Chosen GERS `d1d6bf29-32be-4bd5-b577-68364b00d805` v2, area 672.4 m².
Anchor = footprint ring vertex-mean (-93.24090895, 33.26712572), never the NRHP point
(-93.24089165599997, 33.267118923000055). Frame u at 0°, 31.4×24.6 m footprint bbox
(centre offset u-0.8/v-3.12 m from anchor, folded into frame transform).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows, porch/portico/dormers as documented.
3. Refinement: bands/cornices, chimneys, columns, steps, signage band
   (lettering not modelled) as documented.

Heights eave 8.6 m / total 11.3 m from storey count and photo
proportion. Palette wall [0.76, 0.64, 0.47, 1] roof [0.45, 0.38, 0.33, 1] accent [0.18, 0.22, 0.28, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 78000580 Columbia County Courthouse

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: east arches and upper windows sit on the portico/bbox plane in front of the recessed wall, and the lower east block is solid rather than an open three-arch arcade; north/south inset porch bays are not inset
footprintProblem: none

Identity: definite: score 107.3 point-in-footprint, d1d6bf29-32be-4bd5-b577-68364b00d805.

Critique: Blond brick, two apparent storeys with cornice bands, three bays per elevation, east pedimented portico with upper columns and west centre bay are present. Acanthus/gallery detail is simplified. Regression/detail: openings regular, no dome invented over the interior rotunda (correct per photos), no signage/chimney clutter.
