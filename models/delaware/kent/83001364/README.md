---
nrhp_ref: '83001364'
name: W. D. Burrows House
state: delaware
county: kent
city: Kenton
address: DE 42
gers_id: 374a2215-6ed1-43fd-be38-96a29fc4d5bb
overture_version: 1
status: finished
lon: -75.6752893857143
lat: 39.23618415714286
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001364
anchor:
  lon: -75.6752893857143
  lat: 39.23618415714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d7906e3a38eb52c0d567bdce3c9e43406b05f29139eb52c0c34483143c9e4340c50bd8c438eb52c01fca0688389e4340cceb884336eb52c0d19c50e3399e434037b6e8ae36eb52c076eff2be3b9e43409c61b4d837eb52c0d63fe31d3b9e4340d7906e3a38eb52c0d567bdce3c9e4340
  bbox:
  - -75.6753888
  - 39.2361002
  - -75.675187
  - 39.2362307
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 4e6d4970-99a8-433b-b68d-cc53d0ad9ec8
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001364 — W. D. Burrows House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1350 'Hopewell': c.1830 '2-story, 5-bay, center-hall brick'; northern portion facing west full 2-story 3-bay side-hall, southern slightly lower 2-bay, each own chimneys, Flemish bond, massive corbelled brick cornice, full basement, 2/2 windows shutters facade, 'two front roof surfaces have wide shed dormers with double windows', rear wing L-shape short 3-bay 2-story single interior gable chimney. Photo south/west facade: 5 bays, arched entrance porch in north section, two wide dormers, three chimneys.

MATCH: REASSIGNED to named OSM candidate: top ML 71c3966e 40.6m2 score69.4 dist0.6m is outbuilding-scale, 7629f5b1 232.9m2/22c9c4ba 308.8m2 rectangles east/north are farm buildings; named 'W. D. Burrows House' 138.6m2 score49.1 dist53.8m west toward Route 42, L outline = main block+rear wing. Identity high (name+L form+road side).
Chosen GERS 374a2215-6ed1-43fd-be38-96a29fc4d5bb v1, score 49.1, dist 53.8 m, area 138.6 m2, Overture height None, sources ['OpenStreetMap'], name W. D. Burrows House, evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.76 'W. D. Burrows House'"]. NRHP point [-75.6745676657573, 39.23618335244178] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6752893857143, 39.23618415714286), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.4 m, total 9.8 m. North eave 6.4/ridge 9.2m, south eave 5.9/ridge 8.5m, chimneys 9.8m from Photo; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: L outline; north/south section split and wing extent inferred from photo/text.

## Stage 5 (fix round, judge KJ9 HELD 3.30)
Addressed largest discrepancy: both tall gable dormers rebuilt as wide
(2.6 m) low shed dormers with double windows, one per front roof surface,
shed roofs rising only slightly to meet the main slope and tops below the
ridges, so the front roof silhouette no longer breaks. Added documented
facade shutters at every bay (both storeys, incl. upper centre bay) and a
trim arch band for the arched entrance opening under the pediment.
Recentring not applied: footprint ring in frame coords spans
u -7.23..6.82, v -7.36..5.36, matching the model's extents, so no 0.9 m
v-offset is evident in the geometry. Regression check: 5-bay rhythm and
regular windows unchanged, dormer/shutter/arch all documented in text/photo.
Ran no-args OK (1012 tris), copied candidate.gltf to rounds/stage-5.gltf,
rendered and viewed both obliques: shed dormers sit low in the slopes,
shutters read at the facade bays.

## Judge reviews

Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: The two wide shed dormers with double windows are modelled as tall gable dormers (2.7 m wide, roof rising ~1.5 m) that break the front roof silhouette, and the arched entrance porch is a plain gable canopy with no arch or shutters anywhere on the facade.
footprintProblem: none
Judge KJ9, separate critical judge (did not sculpt). Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Identity: high — reassigned to the named "W. D. Burrows House" OSM candidate (score 49.1, 53.8 m) over outbuilding/farm-building candidates nearer the NRHP point; L outline = main block + rear wing on the Route 42 side, consistent with text/photo. Massing: two-section 5-bay brick block (taller 3-bay north, lower 2-bay south) + 2-story rear L wing with correct roof pitches; whole model shifted ~0.9 m in v from the outline (facade plane correct). Openings: 5-bay facade rhythm with centre door, gable-end and wing windows present; wing upper windows only on the north side, south/east wing elevations under-windowed. Features: corbelled cornice bands and four chimneys (both sections + wing) plausible vs photo, but shed-dormer form, arched porch, and facade shutters — all documented — are wrong or missing. Materials: brick texture/colour and dark roof correct in code, though flat render reads pale. Regularity: bay rhythm regular, no irregular-window regression; silhouette error is the dormers. Fix order: rebuild dormers as wide low shed dormers, add arch + shutters, recentre on footprint.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 4.0/3.5/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Rear-wing side/rear elevations remain under-windowed and the shed dormers are still deeper/taller than the low double-window dormers in the south photo.
footprintProblem: none
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate verified identical to rounds/stage-5.gltf; rendered both obliques and compared with cache-K8 text/photo. Stage-5 fix addressed the prior largest discrepancy: both tall gable dormers are rebuilt as wide low shed dormers with double windows, one per front roof surface, tops below the ridges; documented facade shutters now flank every bay on both storeys and a trim arch band marks the arched entrance under the pediment porch. Massing 4.0 — taller 3-bay north and lower 2-bay south sections plus 2-story rear L wing and chimneys match text/photo. Openings 3.5 — regular 5-bay facade rhythm with centre door; wing elevations sparse. Features 3.5 — corbelled-cornice bands, porch/arch, shutters and shed dormers all documented and legible, arch execution crude. Materials 3.5 — brick texture/colour in code and dark roof (flat render reads pale). Footprint 3.5 — named L outline fits main block plus rear wing; north/south split inferred but no offset evident in geometry. No regression: bay regularity preserved, added detail is evidence-based.
Identity confidence: high (named candidate, L form and road side converge).
