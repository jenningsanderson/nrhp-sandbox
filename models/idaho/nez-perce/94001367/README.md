---
nrhp_ref: '94001367'
name: Booth, Frank, House
state: idaho
county: nez-perce
city: Lewiston
address: 1608 Seventeenth Ave.
gers_id: 9dca0427-928b-48ac-b781-d52d0d8bb118
overture_version: 4
status: finished
held_reason: null
lon: -117.0090476
lat: 46.402756
eave_height_m: 4.3
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001367
sculpt: sculpt.py
anchor:
  lon: -117.0090476
  lat: 46.402756
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000025613a0895405dc077da1a118c334740c630276893405dc0dc15551a8c33474097ac8a7093405dc0166a4df38e334740f5dc9d1095405dc0b12e13ea8e33474025613a0895405dc077da1a118c334740
  bbox:
  - -117.0090982
  - 46.402712
  - -117.008997
  - 46.4028
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001367 — Booth, Frank, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Rectangular block side-gable roof, front porch across front elevation, double door center north facade flanked by two single fixed windows, substantial elaborate central dormer flared gable roof, recessed shingled gable wall, circular window in dormer gable, concrete foundation, asphalt roof, aluminum siding, shingled porch wall, eave brackets, gable overhangs first-story wall ~12in. Photo: symmetric front, central dormer with round window, porch piers.

## Match decision

Chosen 9dca0427 v4 score90 point-in-footprint area73m2 (7.6x9.6m fits photo scale). Rejected 383f9d09/fb8d3f1e neighbors 5-10m.
Anchor = footprint ring vertex-mean (-117.009047600, 46.402756000), never the NRHP point
(-117.00905498699996, 46.402731301000074). Overture 2026-12-16.0, GERS 9dca0427-928b-48ac-b781-d52d0d8bb118 v4,
score 90.0, dist 0.0m, area 73.2m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 7.6x9.6 m frame u at 0° (see sculpt.py), roof/tower massing per nomination. Front north +v; side-gable ridge along u.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.3 m / total 7.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.86, 0.82, 0.72, 1], roof [0.34, 0.3, 0.28, 1], accent [0.93, 0.9, 0.84, 1], texture clapboard.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 94001367

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/3/4/3/5 = 3.80
Verdict: PASS
Largest discrepancy: Porch piers overscaled and dark shingled porch wall missing; dormer round window tiny.
footprintProblem: none — point-in-footprint, area 73m2

Side-gable block, central flared dormer, front porch, double door flanked by fixed windows and steps match symmetric photo.
