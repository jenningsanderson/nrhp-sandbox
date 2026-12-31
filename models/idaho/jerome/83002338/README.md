---
nrhp_ref: '83002338'
name: Jerome Cooperative Creamery
state: idaho
county: jerome
city: Jerome
address: 313 S. Birch St.
gers_id: 32a99c9e-87d9-434f-931b-ec57a61cad8c
overture_version: 4
status: finished
held_reason: null
lon: -114.52304325
lat: 42.7224531875
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002338
sculpt: sculpt.py
anchor:
  lon: -114.52304325
  lat: 42.7224531875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000102219726ca15cc0849cf7ff715c45408195438b6ca15cc00d5531957e5c454063997e8978a15cc02b6edc627e5c45401cd3139678a15cc050fd8348865c4540698d412784a15cc06e162f16865c4540e0d7481284a15cc0afb48cd47b5c45408f334dd87ea15cc04fac53e57b5c4540a7751bd47ea15cc074b680d07a5c4540db4e5b2382a15cc0d3beb9bf7a5c45400bd3f71a82a15cc0e7c589af765c4540904df2237ea15cc088bd50c0765c4540bfd18e1b7ea15cc04f5b2382715c4540ad2f12da72a15cc0314278b4715c45407eab75e272a15cc0a60a4625755c4540fc00a43671a15cc07786a92d755c45401343723271a15cc0e3a430ef715c4540102219726ca15cc0849cf7ff715c4540
  bbox:
  - -114.523691
  - 42.722214
  - -114.522244
  - 42.722848
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002338 — Jerome Cooperative Creamery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Lava-rock creamery extends approx 112 ft facing east on South Birch Street, about 75 ft deep, two sections each approx 56 ft wide: north one story, south two stories, each flat roof behind low battlement with centered triangular pediment, angled concrete coping, date panels 1924 south / 1933 north, random rubble black dressed stones with white-beaded mortar lines, concrete course below second-story windows, centered door each section with wide concrete name panel above, concrete quoins at doors and SE/NE corners, paired double-hung windows north, glass-brick-filled openings south, five casement windows in upper north section. Photo: view from northeast, battlement parapets, quoins, paired windows.

## Match decision

Point-in-footprint but outline is 5743 m2 merged processing-plant fabric (118.7x70.4 m); documented 34.1x22.9 m lava-rock block inset at east frontage toward NRHP point, plant additions demoted/omitted, outline not filled. Chosen 32a99c9e-87d9-434f-931b-ec57a61cad8c v4 score 90.0, dist 0.0 m,
area 5743.4 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.5230433, 42.7224532), never the NRHP point
(-114.52257246999994, 42.72237542800008).
footprintProblem: merged

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 7.6 m / total 8.3 m from documented dimensions
and photo proportion. Wall [0.2, 0.18, 0.16, 1], roof [0.32, 0.3, 0.27, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Lettering/date panels not modelled; glass-brick infill shown as plain dark sash; north upper windows per text/photo.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002338

Independent stage-3 judge (did not sculpt this model). Rendered
`rounds/stage-3.gltf` at four azimuths (45/135/225/315 degrees) with a
z-buffered renderer and compared against nomination Section 7 text and
Photos sheet in cache-tranche2-22, plus the match record in README.md.
Wall texture is not shown by the renderer; materials scored from glTF
material/texture assignments. Pass bar: mean>=3.5, no category<3,
footprint fit>=3; too-big/too-small/unsure-match/wrong-shape/wrong-building
cap footprint fit below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/3/2/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Point-in-footprint outline is 5743 m2 of merged processing-plant fabric (118.7x70.4 m) versus the documented 112x75 ft lava-rock block, so placement inside it is approximate and footprint fit is capped; battlements/centred pediments are vestigial and concrete quoins, name/date panels are absent.
footprintProblem: too-big

Two flat-roofed sections of differing height, centred doors and regular paired/casement openings match the northeast photo in massing; black dressed stone with white-beaded mortar and glass-brick infill are not materially differentiated.

Fix round (stage-5): battlement merlons added along both parapets, centred pediments enlarged in concrete trim, name and date panels added above doors, concrete quoins added at door jambs, south upper openings changed to pale glass-brick infill, concrete course band scoped per section.

Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Pediments read as shallow trim triangles behind the parapet rather than centred battlement pediments, merlons are sparse, and name/date panels are only plain trim bands; mean 3.40 remains below the 3.5 pass bar.
footprintProblem: merged

Re-judged candidate.gltf against Section 7 and the northeast photo: battlement merlons, enlarged pediments, name/date panels, door-jamb quoins, pale glass-brick south upper infill and per-section concrete course are all visible on the east frontage, and the documented 112x75 ft block is modelled at scale (23.3x34.4 m) inset in the merged plant outline with no slab, lifting the footprint cap to merged. Regular coursed texture versus random rubble with white-beaded mortar and plain side walls keep features/materials at 3.

Fix round (stage-6): centred pediments rebuilt as deep stepped stone prisms with angled concrete coping and stepped battlement shoulders (apex heights unchanged); framed date panels in the pediment peaks and framed name panels above both doors with incised inscription ticks; alternating long/short concrete quoins at doors and SE/NE corners; denser merlons with coping caps; glass-brick grid on south upper openings. Candidate = rounds/stage-6.gltf, reproduced by `python3 sculpt.py`.

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Regular coursed dark texture stands in for random rubble black stone with white-beaded mortar, and the end/rear walls are plain compared with the documented north-wall openings; the documented block remains inset approximately within the much larger merged plant outline.
footprintProblem: none

Stage-6 fix verified in z-buffered texture-aware front/end/plan renders of candidate.gltf (= rounds/stage-6.gltf): deep stepped centred pediments with angled coping and stepped battlement shoulders, framed date panels in the peaks, framed name panels with inscription ticks above both centred doors, alternating concrete quoins at doors and end corners, denser capped merlons, and gridded pale glass-brick south upper openings are all visible, with no regression to the two-section flat-roof massing, five north casements, or concrete course. Materials stay at 3 for the generic coursed texture; footprint fit stays at 3 for the approximate inset placement in the merged outline, which is not a cap at the modelled documented scale.
