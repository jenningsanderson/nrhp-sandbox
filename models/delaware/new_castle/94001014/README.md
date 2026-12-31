---
nrhp_ref: '94001014'
name: Walnut Green School
state: delaware
county: new_castle
city: Greenville
address: Jct. of DE 82 and Owl's Nest Rd.
gers_id: 2fc9ffcf-8908-40ea-9bfa-bc362a86d518
overture_version: 2
status: finished
lon: -75.62533788888888
lat: 39.79359373333333
eave_height_m: 3.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001014
anchor:
  lon: -75.62533788888888
  lat: 39.79359373333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b71380da03e852c0322fd16a92e54340755204dd03e852c0257bdf5394e543403f2201fe04e852c0d27c845094e5434027e0320205e852c0dc323be697e5434097080a7206e852c0f47409e297e54340af4ad86d06e852c0a2f8e75894e543401a29a5b107e852c04ffa8c5594e543405bea20af07e852c0a374e95f92e54340b71380da03e852c0322fd16a92e54340
  bbox:
  - -75.6254696
  - 39.7935295
  - -75.6252352
  - 39.7936981
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001014 — Walnut Green School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: one-room stone school, east half early-19th-c., west half c.1919, rear wings c.1924, Colonial Revival remodelling. Rectangular symmetrical five-bay one-story gambrel-roofed white-stuccoed stone main block, wood-shingle roof, centred arched entrance vestibule (green tin arched roof, curved pediment, five-light transom, white weatherboard, double-leaf doors), 8/8 sash with paneled shutters front and rear, east end no openings except louvered lunette, west large tapered exterior stone chimney with lunette, telescoping two-section frame gable rear wings perpendicular at centre (white weatherboard, 6/6 sash, differing heights, east door adjoining wing, two brick chimneys), pump gazebo + stone walls contributing, modern garage noncontributing. Photos pp.1,3,5,7,9,11 vestibule viewed.

Identity confidence: confident — exact Overture name, score 63.1, dist 1.9 m; footprint main block 20.0x6.55 m + centred rear wing matches Sec.7 plan exactly. Chosen GERS 2fc9ffcf-8908-40ea-9bfa-bc362a86d518 v2,
score 63.1, dist 1.9 m, area 223.4 m2,
Overture height 4.717589378356934, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Walnut Green School",
evidence ['dist 1.9m', "name-sim 1.00 'Walnut Green School'"]. NRHP point [-75.62521397099994, 39.793560796000065] (never the anchor).
Match decision: Top candidate kept (score 63.1>=34): exact name, 1.9 m, 223.4 m2. Footprint u-11.25..8.78/v-7.05..-0.5 main + wing u-4.7..2.8/v-0.5..11.5 (ANG 0); vestibule and west chimney protrude slightly beyond footprint per Sec.7/photos; gazebo/garage not modelled.
Anchor = footprint ring vertex-mean (-75.62533788888888, 39.79359373333333), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 3.4 m, total 8.0 m. Main eave 3.4 m, steep gambrel ridge 7.4 m (near-full second storey inside; interior 17'7"x60'9"), west stone chimney 8.0 m, from Sec.7 + Photos pp.3,5,9; Overture height 4.72 m between eave and ridge.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge NJ33 (independent, did not sculpt) — 94001014 Walnut Green School
Final scores: 4.0/3.5/3.5/4.0/4.5 = 3.9
Verdict: PASS
Largest discrepancy: Entrance vestibule roof is a plain gable, not the documented green tin arched roof with curved pediment, and the west chimney is an untapered box.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: One-story five-bay main block under a steep gambrel, centred vestibule, telescoping two-section rear wings at differing heights and large west chimney match Sec.7/Photos pp.1,3,5,7,9. Front/rear four 8/8 windows, east and west lunettes, wing sash and east wing door are documented; rear/wing shutters missing and wing window counts partly inferred. Pump gazebo not modelled. Materials scored from sculpt.py: white stucco, brown wood-shingle roof, green accent vestibule roof/shutters match. Footprint main block plus centred rear wing matches the plan exactly; vestibule and chimney protrude as documented.
Identity confidence: confident — exact Overture name, 1.9 m, footprint plan matches Sec.7/photos.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
