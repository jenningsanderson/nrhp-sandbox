---
nrhp_ref: '83001341'
name: Steel, James, House
state: delaware
county: new_castle
city: Newark
address: 1016 W. Church St.
gers_id: b3258ab7-e291-4a35-8358-239536e2d0a6
overture_version: 2
status: finished
lon: -75.78587096666666
lat: 39.691234466666664
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001341
anchor:
  lon: -75.78587096666666
  lat: 39.691234466666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e53cadec4cf252c0a96d1ee27ad84340d932cf004df252c02268716b77d84340bc3c9d2b4af252c0cf3b044477d84340100de60a4af252c0a8f11cdb7cd843408c0eed084cf252c0d8a3cbf67cd84340444882154cf252c086f35fd67ad84340e53cadec4cf252c0a96d1ee27ad84340
  bbox:
  - -75.7859499
  - 39.6911397
  - -75.7857692
  - 39.6913136
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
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

# 83001341 — Steel, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

REASSIGNED from top candidates inside the 15.76-acre nominated parcel (scores 60.0/49.0/45.0, unnamed, modern houses on the subdivided parcel) to candidate b3258ab7 named "James Steel House" (score 46.2, dist 102.6 m from the parcel locator point, polygon-overlap 1.00, area 250.8 m2). Corroborated by text: church ~200 ft west of the Steel House, and this footprint sits east of the Head of Christiana footprint; T-plan outline matches. Identity confident by exact name + plan.
Chosen GERS b3258ab7-e291-4a35-8358-239536e2d0a6 v2, score 46.2, dist 102.6 m,
area 250.8 m2, Overture height 5.740821361541748, name 'James Steel House',
evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.65 'James Steel House'"]. NRHP point [-75.78468410173113, 39.69168314722351] (never the anchor).
Anchor = footprint ring vertex-mean (-75.78587096666666, 39.691234466666664), unverified.

## Evidence

Text: "eighteenth century main block doubled by a facade addition in the 1880s, rear additions created an overall T-plan...original two story, two bay, double pile, brick dwelling stuccoed, wood-shingled gable roof, interior end chimney at west endwall, nine-over-six first floor, six-over-six second, pent eave on facade, Greek Revival door surround...1880s two story two bay frame wing, balanced four bay facade, two story bay window on endwall, pointed-arch attic window, German siding, two-over-two sash, shutters...rear two story two bay frame wing with interior end chimney, one story pantry later two story, shed-roofed porch along east elevation of rear wing". Photos pp.1,3 viewed (facade; rear/east with dormer and porch).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/porches/chimneys as documented; lettering not modelled.

Form modelled: White stucco/siding 4-bay 2-story facade block (stuccoed brick west half with pent eave + Greek Revival door, frame east half), shingled gable, end chimneys, 2-story east bay window with pointed-arch attic window, T-plan rear frame wing + pantry with shed porch on its east side, rear dormer.

Heights: eave 6.4 m, total 10.0 m. Main eave 6.4/ridge 9.4 m, rear wing eave 5.8/ridge 8.6 m from Photos pp.1,3; Overture height 5.74 m approx eave of rear wing, not total.

## Uncertainties / footprint problems

Locator point is parcel-scale (102.6 m from chosen footprint); anchor is footprint vertex-mean, unverified. Footprint south block depth (11.7 m) exceeds a double-pile main block; model main depth 9.7 m inset from rear, rear wing fills the footprint north arm. Springhouse/sheds (contributing outbuildings) not modelled — house only.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised.

## Judge reviews

# Judge NJ21 (separate critical judge, did not sculpt) — 83001341 Steel, James, House
Final scores: 3.5/4/3.5/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: Two-story east bay window is a flat projecting slab, not the canted bay in the photos, and the stuccoed-brick west half wears the same clapboard texture as the frame wing.
footprintProblem: too-big

Justification: Massing/roof 3.5 — 4-bay 2-story facade block, T-plan rear frame wing and later two-story pantry with shed porch match text/photos; pantry/bay roof forms simplified. Openings/bays 4 — regular 4-bay facade with door second from west under the west-half pent eave, pointed-arch east attic window, rear dormer; shutters only on facade. Features 3.5 — pent eave, Greek Revival door surround mass, three chimneys and shed porch present; bay-window cant and shutter coverage missing. Materials/color 3.5 — white palette WALL [0.9,0.88,0.82] clapboard texture (avg RGB 215,209,197) suits German siding but not stuccoed brick; brown-grey shingle roof plausible. Footprint fit 3 — main depth inset from an over-deep south block, rear wing fills the T arm, anchor unverified.
Identity: Confident — exact-name footprint east of Head of Christiana church as the text places it, T-plan corroborates; parcel locator point is not the anchor.
