---
nrhp_ref: '73000680'
name: Standrod House
state: idaho
county: bannock
city: Pocatello
address: 648 N. Garfield Ave.
gers_id: 5584c14a-a8a2-4990-8cb5-70c65091a587
overture_version: 4
status: finished
held_reason: null
lon: -112.45724725
lat: 42.8650995
eave_height_m: 8.2
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000680
sculpt: sculpt.py
anchor:
  lon: -112.45724725
  lat: 42.8650995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000207d93a6411d5cc0172cd505bc6e454090bc7328431d5cc010070951be6e4540a1d9756f451d5cc01d1d5723bb6e454048dc63e9431d5cc0244223d8b86e4540207d93a6411d5cc0172cd505bc6e4540
  bbox:
  - -112.457363
  - 42.865016
  - -112.457132
  - 42.865183
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000680 — Standrod House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Rusticated gray/pink sandstone mansion, impressive size/rich decoration, letter S central block high above front porch (lettering not modelled), large tower one facade corner, small tower opposite corner with open-work metal cone repeating large tower steeple, cast-iron roof-comb cresting, long wooden verandah west+south sides following facade, turned balusters/brackets, twelve rooms 3252sqft. Photo: round corner tower conical roof, gabled center, small turret, wraparound porch.

## Match decision

Chosen 5584c14a v4 score35.0 dist5.0m area168m2 margin over 28.4. Rejected neighboring houses 11m+.
Anchor = footprint ring vertex-mean (-112.457247250, 42.865099500), never the NRHP point
(-112.45737776099998, 42.86503263800006). Overture 2026-12-16.0, GERS 5584c14a-a8a2-4990-8cb5-70c65091a587 v4,
score 35.0, dist 5.0m, area 168.4m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 15.7x10.8 m frame u at 43.6° (see sculpt.py), roof/tower massing per nomination. Front -v long face; round tower at -u/-v corner via s.cyl, small turret opposite.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 8.2 m / total 16.5 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.62, 0.55, 0.48, 1], roof [0.3, 0.28, 0.3, 1], accent [0.85, 0.8, 0.7, 1], texture ashlar.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 73000680

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Detached finial/cresting fragment floats above roof; rear elevation blank.
footprintProblem: none — dist 5.0m, area 168m2

Large round corner tower and small turret with conical roofs, verandah, cresting and sandstone palette match mansion photo evidence.
