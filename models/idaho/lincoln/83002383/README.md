---
nrhp_ref: '83002383'
name: Oughton, Jack, House
state: idaho
county: lincoln
city: Shoshone
address: 123 N. Beverly St.
gers_id: 99ed0aa9-c411-4a78-8dfb-fbae97eaea2a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.4031225
lat: 42.936664
eave_height_m: 3.5
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002383
sculpt: sculpt.py
anchor:
  lon: -114.4031225
  lat: 42.936664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af997cb3cd995cc00da837a3e6774540af997cb3cd995cc021af0793e2774540624a24d1cb995cc021af0793e2774540624a24d1cb995cc00da837a3e6774540af997cb3cd995cc00da837a3e6774540
  bbox:
  - -114.40318
  - 42.936602
  - -114.403065
  - 42.936726
footprint_problem: unsure-match
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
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

# 83002383 — Oughton, Jack, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story approx 28x48 ft with basement, shingled hipped roof close eaves exposed rafters, central stone chimney, full inset porch ~8 ft wide on narrow front, battered corner piers and half piers flanking centred entrance with square concrete caps, white square wooden columns, centred front door, single/paired 1/1 sash, white concrete lintels/sills, rear inset porch enclosed in cinder block with red-brick columns. Photo from east viewed.

## Match decision

Top candidate 82 m2 fragment (7.5x10.9 m) rejected as too-small; chosen 99ed0aa9 13.7x9.4 m/128 m2 at 6.6 m, score 33.4, converging with documented 14.6x8.5 m. Assumptive reassignment, unsure-match. Chosen GERS `99ed0aa9-c411-4a78-8dfb-fbae97eaea2a` v2, score 33.4, dist 6.6 m, area 128.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.403122500, 42.936664000), never the NRHP point (-114.40314042299997, 42.936785678000035).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 90.0 degrees, 13.7x9.4 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 3.5 m/total 5.9 m one-story hip from photo.
Wall [0.17, 0.15, 0.14, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Front at east end taken as u-; rear enclosure simplified. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 2.80, footprintProblem: unsure-match)

Hip raised to photo pitch (total 6.8 m); 8 ft inset porch recessed wall, battered corner/half piers, square concrete caps, white square columns seated; tall central stone chimney; rear cinder porch + red-brick columns. Identity unverified; cap: unsure-match.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002383 Oughton, Jack, House (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Centred front door with paired/single 1/1 plain sash, side windows, dark lava walls and white columns are present. But roof pitch contradicts photo/total height, battered corner/half piers with square concrete caps are token tabs, central stone chimney is an off-centre stub with cream cap, rear cinder-block inset porch with red-brick columns absent (plain rear door/windows instead). Reassigned footprint unsure-match, capped.

Fix instructions: 1. Verify identity/footprint before pass. 2. Raise hip roof pitch to photo, exposed rafter eaves. 3. Build 8 ft inset porch depth with battered piers, half piers and white square columns. 4. Central stone chimney taller; rear enclosed porch in cinder block with red-brick columns.

Scores: 2.5/3.5/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Hipped roof is nearly flat and inset porch has no depth — columns sit on the facade plane.
footprintProblem: unsure-match

Final scores: 3/3/3/2.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Porch windows regressed to squat openings and brown roof/rear wall contradict shingles and cinder block; identity unsure.
footprintProblem: unsure-match
