---
nrhp_ref: 01000182
name: Stein House
state: kansas
county: clark
city: Ashland
address: 420 Cedar St.
gers_id: 2518742a-3397-4d69-ace8-122b98da37a8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.7641057625
lat: 37.178664275
eave_height_m: 2.6
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000182
sculpt: sculpt.py
anchor:
  lon: -99.7641057625
  lat: 37.178664275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006002b7eee6f058c08d0f0e51e0964240593cabbbe8f058c0045a153ce0964240a10216afe8f058c0833fb26fdd964240909d5cf8e6f058c07735d483dd964240a8df2af4e6f058c0a1720289dc9642408a11d3cfe5f058c0ee6b6e96dc964240a26aaadde5f058c0a56b8198df9642400d045cebe6f058c0ed31ec8bdf9642406002b7eee6f058c08d0f0e51e0964240
  bbox:
  - -99.7642049
  - 37.1786052
  - -99.7640266
  - 37.1787206
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000182 — Stein House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied per JUDGE.md; awaiting independent re-judge. Judge scores in JUDGE.md.

## Evidence

1950 one-story three-bedroom modified Westchester Deluxe Lustron, 31x47 ft (8 ft longer than standard), Surf Blue porcelain-enameled steel panels, white trim, dark brown steel-shingle roof, concrete slab, west-facing front-gabled rectangular plan, projecting tripartite bay window on south wall east of SW corner, flush tripartite windows south/west/north, pairs of three-light casements east/south/north, aluminum awning over tripartite window north of front door, enameled steel-shingled awnings on triangular brackets over east and west doorways, associated three-car Lustron garage (not modelled; NumCBldg 2). Section 7 read; Photo 1 viewed (front gable, awning, door right).

## Match decision

Chosen 2518742a-3397-4d69-ace8-122b98da37a8 v4, score 90.0 point-in-footprint, dist 0.0 m, area 152.2 m2, bbox 15.8x12.8 m vs documented 14.3x9.4 m/135 m2 (ML footprint oversize/L-shaped, likely porch/awnings), margin 64.9. Identity confidence high; footprint fit flagged oversize.
Chosen footprint area 151.6 m², bbox 15.8×12.8 m, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-99.7641057625, 37.178664275), never the NRHP point [-99.76406136299994, 37.17867432200006].

## Model / stages / palette / heights

1 footprint-rooted front-gable Lustron block; 2 tripartite/casement openings, west+east doors; 3 projecting south bay, door/window awnings, eave trim band, slab base.
Heights eave 2.6 m / total 4.2 m. Eave 2.6m/total 4.2m from Lustron form + photo proportion; Overture height 4.74m.
Gaps/inference flagged in held_reason and above; unseen elevations follow the documented rhythm; lettering/inscriptions not modelled.
5. Stage-5 fix per JUDGE.md: documented 31x47 ft (9.4x14.3 m) plan centred on ML bbox centre instead of filling oversize 15.8x12.8 m L-shaped ML bbox; explicit tripartite (3 lights) and casement pairs; projecting south bay now carries its tripartite window + side lights on the bay face; separate west window awning and bracketed west/east door awnings; 2 ft porcelain-enamel panel seams on south/west. Verified no-arg run + render; regression: no added undocumented features.

## Judge reviews

# Independent judge — 01000182 Stein House

Scores: 3/2/2/4/2 = 2.6
Verdict: HELD
Largest discrepancy: The model fills the oversize 15.8x12.8 m ML bounding box as a full rectangle instead of the documented 31x47 ft (9.4x14.3 m) Lustron plan and L-shaped footprint, making the house far too wide/squat and overfilling the footprint notch.
footprintProblem: too-big

Evidence compared: nomination Section 7 text and exterior photographs Views 1-4 (cache-ks2-8), README match decision, sculpt.py, and a fresh render of candidate.gltf. Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit.

- Massing/roof (3): One-story west-facing front-gabled form with slight eave overhang is recognisable. Excess width lowers the apparent roof pitch and destroys the narrow Lustron proportions seen in View 1; the associated garage is correctly not modelled as part of the house.
- Openings/bays (2): West tripartite window and door, south/north windows and east door are placed broadly as documented, but tripartite/casement subdivisions are not modelled, the east pair of three-light casements is a single window, and the projecting south tripartite bay window is hidden behind its own solid surround box, leaving a blank panel on the principal long elevation.
- Features (2): South bay projection and door awnings are attempted, but the west awning is one oversized slab spanning window and door instead of the documented separate aluminum window awning and bracketed enameled-steel door awning. Triangular brackets, steel gutters/downspouts/trellis, panel seams and gable-end narrow panels are absent.
- Materials/color (4): Surf Blue walls, white trim and dark brown roof in the specification match Section 7; metal texture is appropriate, though porcelain-enamel panel articulation is missing.
- Footprint fit (2): Identity is strong (point-in-footprint, score 90.0), but footprint/model fit is poor: 152.2 m2 L-shaped ML footprint with 15.8x12.8 m bbox versus documented about 135 m2, and the rectangular model (about 202 m2) extends beyond the footprint notch.

Regression/detail check: Openings are regular but over-simplified into single panes; the blank south bay is a detail regression against the documented projecting tripartite window. Silhouette details checked: front gable, projecting bay, separate awnings and slab base; no chimney, dormer, signage or spire/statue is documented or modelled, correctly.

## Independent re-judge — stage-5

Final scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: The documented 14.3x9.4 m rectangle is now the right size but is merely centred on the oversize L-shaped ML bbox, so its NE and SW corners still cross the footprint notches and its placement within the merged house/garage footprint is unverified; tripartite windows also read as three equal lights rather than a large fixed plate flanked by four-light casements.
footprintProblem: too-big

Evidence compared: nomination Section 7, exterior Photo View 1 (cache-ks2-8), README/sculpt.py stage-5 fix, fresh renders of stage-5 (= candidate.gltf, md5 match) and stage-3. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Wall colour judged from sculpt palette (Surf Blue [0.42,0.6,0.7]); the flat renderer shows textured walls beige.

- Massing/roof (4): Stage-5 fix works — one-story west-facing front-gabled 31x47 ft plan, shallow roof, slight overhang, garage correctly excluded; proportions now match View 1 instead of the stage-3 squat bbox block.
- Openings/bays (3): West tripartite + door, south flush tripartite/casement pair, east door + casement pair, and the projecting south bay now carries its tripartite window and side lights (blank-bay defect fixed). But all tripartite lights are equal 0.72 m panes with no large centre plate or four-light casement subdivision, and north counts are inferred.
- Features (3): Separate west window awning and west/east door awnings replace the single oversized slab; bay, slab base and 2 ft panel seams present. Awnings are flat slabs on post-like strips, not sloped enameled-steel on triangular brackets; steel gutters/downspouts/trellis and narrow gable-end panels are absent, seams only on south/west with no horizontal panel grid.
- Materials/color (4): Surf Blue porcelain-enamel walls, white trim, dark brown steel-shingle roof per Section 7; panel articulation partial.
- Footprint fit (3): Identity strong (score 90.0, point-in-footprint) and model no longer fills the 15.8x12.8 m ML bbox, but centred placement crosses the L notches (model x -8.03..6.27, y -4.85..4.55 vs footprint legs offset NE/SW), so fit is adequate, not verified.

Regression/detail check vs stage-3: Clear improvement, no regression — narrower documented plan, windowed bay, subdivided tripartite/casement openings, separate awnings. Openings are regular; added seams/awnings are evidence-based, no undocumented complexity. Silhouette: front gable, projecting bay, separate awnings correct; no chimney/dormer/signage/spire/statue documented or modelled.
