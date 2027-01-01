---
nrhp_ref: 87001133
name: Timber Creek Campground Comfort Station No. 247
state: colorado
county: grand
city: Estes Park
address: Timber Creek Campground
gers_id: 3f09ef1c-4921-4c6d-8914-80a71f84d84c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.8523405
lat: 40.378612399999994
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001133
sculpt: sculpt.py
anchor:
  lon: -105.8523405
  lat: 40.378612399999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000006ddb98b765ac022de3aff76304440dbca01718d765ac0e60709ac77304440344179c48d765ac00bfec8be75304440597c540d8c765ac047d4fa11753044400006ddb98b765ac022de3aff76304440
  bbox:
  - -105.8524028
  - 40.3785727
  - -105.8522782
  - 40.3786521
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001133 — Timber Creek Campground Comfort Station No. 247

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; weak/assumptive match identity; log comfort station. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Intermedlate Owner(s): HI None____________________ None ***PHYSICAL DESCRIPTION*** TYPE OF STRUCTURE (NPS 28 CODE)s ARCHITECTURAL CHARACTER (STYLE): BU _________ NPS Rustic Architecture SITE (INCLUDE ORIENTATION OF STRUCTURE): Pine forest with native grasses and soils OVERALL BUILDING PLAN (FOOTPRINT): Rectangular OVERALL DIMENSIONS: 25'0" by ll'O" COMPOSITION (NPS 28 CODE): . CHIMNEYS: One—metal vent pipe PORCHES: None WINDOWS: Predominantly single-light hoppers. Brown, rectangular wood frames, flat arches WD___________ STORIES: one DOORS: Two—single, brown, board and batten FOUNDATION: Low, of poured concrete ADDITIONS: None WALLS: Vertical, diagonal and horizontal exterior log bracing over board and batten frame, brown INTERIOR PLAN: ROOF: Gable. Brown wood shingles with exposed log rafter ends Two rooms used as comfort station INTERIOR FINISHES: Walls and Ceiling: Floor: poured concrete SIGNIFICANT ARCHITECTURAL FEATURES (INCLUDING INTERIOR AND SETTING) FOR PARK PLANNING PURPOSES: exposed wood frame

## Match decision

Chosen GERS `3f09ef1c-4921-4c6d-8914-80a71f84d84c` v1, score 12.4, dist 27.6 m,
area 62 m², sources OpenStreetMap. score 12.4 dist 27.6m area 62m2 margin 12.4; WEAK/assumptive match (nearest by far, next candidate 197.7m) flagged held-identity.
Anchor = footprint ring vertex-mean (-105.8523405, 40.378612399999994), never the NRHP point [-105.85202885399997, 40.37843386800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.2×6.7 m block on footprint axes
   (u at 165.6°, front at +v), gable roof per nomination/photo.
2. Openings/features: 2 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; log comfort station.

Heights eave 3.6 m / total 5.9 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette log walls [0.4, 0.3, 0.22, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 87001133 Timber Creek Campground Comfort Station No. 247

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2.5/2/2/2.5 = 2.30 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: 25x11ft log-braced comfort station modelled as pale house on more than double footprint
footprintProblem: too-big
