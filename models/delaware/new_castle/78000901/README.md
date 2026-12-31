---
nrhp_ref: '78000901'
name: Dean, Joseph, & Son Woolen Mill
state: delaware
county: new_castle
city: Newark
address: Race and Deandale Sts.
gers_id: f743f791-c8a8-4f39-bff5-bafc9e72715a
overture_version: 2
status: finished
lon: -75.7455610111111
lat: 39.68950141666667
eave_height_m: 14.0
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000901
anchor:
  lon: -75.7455610111111
  lat: 39.68950141666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000a2d3f36eacef52c06f826f9a3ed84340f5447cccacef52c0828c800a47d843403fb3dab2b2ef52c0f419506f46d843402e5ff29ab2ef52c0a269e44e44d8434037291609b7ef52c0d1634ada43d84340f062ab15b7ef52c024d236fe44d843409673cef4b7ef52c0729d90e744d84340a899a4e8b7ef52c0846adecc43d843404b08b18ebeef52c096c1621e43d8434057128f7abeef52c014e97e4e41d843406f23af18bfef52c073f1b73d41d84340926f5b00bfef52c0aac8320e3fd84340877f2260beef52c04bc0f91e3fd843401c28f04ebeef52c07545df933dd84340d929b1c6b4ef52c04b08b18e3ed84340f16b7fc2b4ef52c0da38622d3ed843407b2a4c84b2ef52c0225bf1683ed84340feac437fb2ef52c0f8510dfb3dd84340a2d3f36eacef52c06f826f9a3ed84340
  bbox:
  - -75.7460386
  - 39.6893792
  - -75.7448995
  - 39.689668
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 78000901 — Dean, Joseph, & Son Woolen Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Nomination Sec.7: 'The four-story stone structure has twelve-over-twelve light sash, set into segmentally-arched frames. A corbelled brick cornice caps the wall; the roof is flat. It is approximately 200' x 62' and has a brick fifth story over half its length. Abutted to this is a 100' x 112' structure... also of stone, and is four stories with a brick cornice and flat roof... windows have elliptical frames with double twelve-over-twelve sash.' Photos 1-3 viewed: long stone mill range from north, alley/south wall, elevated walkways; Photos 4-8 shipping building/carriage house are other complex buildings, not modelled.

## Match decision

Top candidate accepted: exact Overture name 'Joseph Dean & Son Woolen Mill', score 79.2, dist 11.1 m, area 2133.1 m2, polygon-overlap 1.00. Footprint is the merged Buildings 1+2 stone range (97x32 m); frame additions Nos.3-4, shipping No.6 and carriage house are outside this footprint and flagged, not modelled.
Chosen GERS f743f791-c8a8-4f39-bff5-bafc9e72715a v2, score 79.2, dist 11.1 m,
area 2133.1 m2, Overture height 19.82284927368164, name 'Joseph Dean & Son Woolen Mill',
evidence ['dist 11.1m', 'polygon-overlap 1.00 of footprint', "name-sim 0.81 'Joseph Dean & Son Woolen Mill'"]. NRHP point [-75.745069593146, 39.6893008213041] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7455610111111, 39.68950141666667), unverified.
No Mapillary used (no panoramas returned near Garrett/Pyle; NPS photos
sufficient for form).

## Model / stages / heights

Form modelled: West stone Building 1 (4 stories, flat roof, brick fifth story over western/central half) abutted by wider east stone Building 2 (4 stories, flat roof), segmental/elliptical arched 12/12 sash rows, corbelled brick cornice bands, arched race opening at west end.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 14.0 m, total 17.5 m. Four-story stone mills eave 14 m, brick fifth story to 17.5 m (Photos 1-3; Overture height 19.8 m includes fifth story/roof plant).

## Uncertainties

Exact Building 1/2 split and fifth-story extent inferred from footprint step at u~24 and Photo 1; unseen south bays follow north rhythm; elevated walkways/fire escapes not modelled.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Note: rounds/stage-3.gltf re-saved as an exact copy of candidate.gltf (same geometry; slug bytes) after render check.

## Judge reviews

# Judge NJ15 (separate critical judge, did not sculpt) — 78000901 Dean, Joseph, & Son Woolen Mill
Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.8
Verdict: PASS
Largest discrepancy: Brick fifth story is inset and stone-textured like the walls below, and the elevated walkways/fire escapes of Photos 2-3 are omitted.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Long four-story flat-roofed stone range with wider east Building 2, regular segmental-arched sash rows on both long walls, corbelled cornice bands and west race arch match Section 7 and Photos 1-3 in silhouette and rhythm; no regularity/regression defect. Materials judged from palette/baseColor (stone texture WALL 0.58/0.52/0.44, dark roof, cream trim; renderer beige not penalised) — stone reads right, but cornice/fifth story should be brick, not cream/stone. Footprint is the merged Buildings 1+2 range (exact Overture name, 2133 m2 vs ~2048 m2 modelled); frame additions, shipping building and carriage house are outside it and correctly not modelled, though the ground plinth overshoots south.
Identity: Confirmed — exact-name footprint at Race/Deandale, form and dimensions (200x62 ft + 100x112 ft) converge with the nomination; this is Buildings 1-2 of the mill, not the shipping/carriage buildings in Photos 4-8.
