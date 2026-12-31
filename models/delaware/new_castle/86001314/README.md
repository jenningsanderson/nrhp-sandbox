---
nrhp_ref: '86001314'
name: Stewart, James, House
state: delaware
county: new_castle
city: Glasgow
address: CR 401
gers_id: f6c1933c-2a2e-4af0-b5aa-15c373195092
overture_version: 2
status: finished
lon: -75.7153158
lat: 39.6007052
eave_height_m: 6.9
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001314
anchor:
  lon: -75.7153158
  lat: 39.6007052
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000041834d9dc7ed52c04bd2904ce2cc43401d82f45ec6ed52c039c3c36ae2cc4340ca9aa26dc6ed52c0744b06dbe3cc4340ca9aa26dc6ed52c03847c263e4cc434059c8b7d2c6ed52c0f6854666e4cc4340b2e20adec6ed52c09677d503e6cc434057d0b4c4caed52c025d698c6e5cc43407b05589acaed52c06e0498e8e2cc4340f3b7f3b3c7ed52c07a6a9a1ce3cc434041834d9dc7ed52c04bd2904ce2cc4340
  bbox:
  - -75.715501
  - 39.6006561
  - -75.7152326
  - 39.6007695
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001314 — Stewart, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photos 1,3,5,7 viewed. 'three distinct two-story, gable-roofed, brick sections joined at the endwalls, plus a one-story, brick, lean-to... separate rooflines of graduated height, tallest at west... six-over-six sash... hip-roofed porch with four chamfered posts... standing seam metal, painted red... three shed-roofed porches across the rear... exposed endwall two louvered windows in the gable, on either side of an interior brick chimney.' Photo 7: rear shed porches + glass sunroom/lean-to SE; smokehouse/shop are separate outbuildings, not modelled.

Match decision: Top candidate chosen: score 107.1, dist 0.0 m, area 223.3 m2, point-in-footprint, Overture name 'James Stewart House'. Smokehouse candidate (24.5 m2, 2.1 m) rejected by name/size. SE footprint block read as lean-to/sunroom merged with rear porches. Identity confident.
Chosen GERS f6c1933c-2a2e-4af0-b5aa-15c373195092 v2, score 107.1, dist 0.0 m,
area 223.3 m2, Overture height 4.858426094055176, name 'James Stewart House',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.68 'James Stewart House'"]. NRHP point [-75.71525782399993, 39.60067032300003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7153158, 39.6007052), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Three graduated brick gable sections (west tallest), red standing-seam roofs, 4 chimneys, hip porch on north front, rear shed porches, SE 1-story lean-to/sunroom.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   porches/columns/chimneys/cupola as documented; lettering not modelled.

Heights: eave 6.9 m, total 10.6 m. West eave 6.9/ridge 9.8 m, center 6.4/9.1, east 5.9/8.4 (graduated rooflines, Photo 1), chimneys to 10.6; Overture height 4.86 m is below eaves, not used.
Uncertainties: Section split points inferred from bay counts; lean-to vs sunroom split in SE block inferred; east wing facade bay count follows text (1 bay) over photo ambiguity.

## Judge reviews

# Judge — 86001314 Stewart, James, House (New Castle NJ28, separate critical judge, did not sculpt)

Final scores: 4/3/3/4.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Rear three shed porches are modelled as one continuous floating shed roof and the SE lean-to/sunroom glazing renders as irregular crossed triangles, with no dark shutters on the regular sash.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC28) and candidate.gltf render (judge-scratch-NJ28 sheets; fresh renders for all but 86002917, whose cached render was used after renderer timeout). Flat renderer shows textured walls as tan with painter-sort triangles; materials judged from sculpt.py palette/texture, geometry from render + code. Separate critical judge NJ28, did not sculpt.

Justification: Massing: three graduated two-storey gable sections, tallest west, plus SE one-storey lean-to match text/Photo 1 well. Openings: west 3-bay, centre door+2 bays, east 1-bay front and regular rear registers are plausible, but sunroom glazing is irregular in render and shutters absent. Features: hip front porch on four posts, rear shed porches, cornices/stringcourse and four chimneys present; rear porches should be three separate sheds, not one continuous roof. Materials: brick palette/texture with red standing-seam roof [0.48,0.24,0.19] matches text exactly. Footprint: point-in-footprint and Overture name match, but SE block merges lean-to/sunroom with rear porches, so section splits are inferred.

Identity confidence: high — Overture name 'James Stewart House', point-in-footprint and graduated three-section form converge.
