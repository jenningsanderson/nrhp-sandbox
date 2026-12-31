---
nrhp_ref: 03000906
name: Hotel Congress
state: arizona
county: pima
city: Tucson
address: 303-311 E. Congress St.
gers_id: 4f515f94-91c7-409d-8ab8-9b09f424ac1e
overture_version: 2
status: held
held_reason: 'identity_held: NRHP point offset ~203m north of named footprint; identity
  rests on Overture name + size/height convergence'
lon: -110.96661653
lat: 32.22226583
eave_height_m: 8.4
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000906
sculpt: sculpt.py
anchor:
  lon: -110.96661653
  lat: 32.22226583
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000001c7bf6dcbd5bc0990e9d9e771c40404aa1e2eee2bd5bc06a5cee82771c404068d196cee2bd5bc044858f2d701c404094ec2296debd5bc079985187701c4040b2648ee5ddbd5bc008533992701c4040a760e86cdcbd5bc0433dd8bd701c4040f545e7a1dbbd5bc0e4349fce701c4040e9279cdddabd5bc0976945e5701c4040795e85efd8bd5bc06713bb11711c404091b75cfdd8bd5bc0adb94846731c40404211418bdbbd5bc028c984a9771c4040001c7bf6dcbd5bc0990e9d9e771c4040
  bbox:
  - -110.9669759
  - 32.2221734
  - -110.9663657
  - 32.2224018
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity_held: NRHP point offset ~203m north of named footprint; identity
    rests on Overture name + size/height convergence'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000906 — Hotel Congress

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1919 Hotel Congress, two stories after 1934 fire (orig. three), Spanish Colonial Revival two-part block, variegated wire-cut brick upper, white-plaster ground piers/copper-framed sheet glass, cornice belt band, mission-tile parapet caps, penthouse with pitched shingle roof and arched casements, 8/1 double-hung upper windows, north marquee with scalloped edging, south Congress facade, beveled SW corner entry. Section 7 read; Photos PDF fetched, text-led.

## Match decision

Chosen GERS `4f515f94-91c7-409d-8ab8-9b09f424ac1e` v2, score 17.1, dist 203.2 m,
area 1233.4 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'The Historic Hotel Congress'.
identity reassigned by name: chosen 'The Historic Hotel Congress' 203.2m from offset NRHP point, area 1233.4m2, bbox 57x25m, height 8.49m; nearer unnamed 333.2m2 fragment north of Congress explicitly rejected. identity_held: NRHP point offset ~203m north of named footprint; identity rests on Overture name + size/height convergence.
Anchor = footprint ring vertex-mean (-110.96661653, 32.22226583), never the NRHP point
(-110.96742958299996, 32.22419432500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 52×22 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.66, 0.38, 0.28, 1], roof [0.58, 0.3, 0.2, 1], accent [0.94, 0.9, 0.82, 1], texture brick —
chosen to read as documented material, not generic tan. Heights eave 8.4 m /
total 11.2 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 3/4/3/3/4=3.40 HELD): penthouse enlarged to a prominent 20x12 m gabled pavilion (walls to 11.0 m, ridge 13.1 m) with five arched casements per long side; west-facing roof sign band on truss legs above the penthouse roof (lettering not modelled, per Section 7 sign facing west); marquee given fascia plus a row of scallop cylinders; main roof is now thin pale composition (trim) inset behind a raised parapet with mission-tile cap band, replacing the flat red slab; white-plaster ground piers differentiate the storefront level from the brick upper floor; beveled SW corner entry added as a diagonal wall. Accent darkened to dark glass. Regression vs stage 3: regular 13-bay rhythm kept. Palette wall variegated brick, roof mission tile, accent dark glass/sign face, trim white plaster/composition.

## Judge reviews

# Judge review — 03000906 Hotel Congress (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: the penthouse is sunken and tiny under a flat red roof slab, whereas the photo shows a prominent gabled penthouse pavilion; the HOTEL CONGRESS roof sign and scalloped marquee are absent.
footprintProblem: none

Critique: Long two-story block on the exact-name footprint (NRHP point ~203 m north; size/height converge, identity_held) with regular 13-bay upper windows, ground storefronts, belt band and marquee slab is a good start. Roof should read laid composition behind mission-tile parapet caps, not a red slab; white-plaster ground piers vs variegated brick upper are not differentiated in the single wall palette. Beveled SW corner entry is missing.

Regression/detail check: Bay rhythm is commendably regular, no overlapping-window regression; silhouette/detail check fails on penthouse scale, roof sign (documented in photo) and scalloped marquee edging.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: roof sign is an unlettered band on truss legs and the scalloped marquee edging is barely legible, so the documented HOTEL CONGRESS lettering still does not read
footprintProblem: none

Critique: Stage-5 fix verified: prominent gabled penthouse pavilion with arched casements, pale composition main roof inset behind mission-tile parapet cap (red slab gone), white-plaster ground piers differentiated from variegated brick upper, beveled SW corner entry, sign band and scalloped marquee fascia attempted. Regular 13-bay upper windows and ground storefronts on the exact-name footprint.

Regression/detail check: Regression vs stage 3: 13-bay rhythm kept with no overlapping-window regression; detail check: penthouse scale fixed, sign/marquee present but lettering/scallops simplified, no invented dormers/chimneys.
