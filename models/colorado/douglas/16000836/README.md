---
nrhp_ref: 16000836
name: Dyer, Samuel, House
state: colorado
county: douglas
city: Castle Rock
address: 208 North Cantril St.
gers_id: b461771e-5599-479e-8b18-b78f82c4ee68
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.8557508
lat: 39.3716373
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000836.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000836.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000836
sculpt: sculpt.py
anchor:
  lon: -104.8557508
  lat: 39.3716373
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000003ed3a6c5365ac04fe61f7d93af43406b22d85dc5365ac0d4bc3ece8faf43404f852e97c3365ac0f892212290af4340e3a029e0c3365ac073bc02d193af4340003ed3a6c5365ac04fe61f7d93af4340
  bbox:
  - -104.8558137
  - 39.3715761
  - -104.8556879
  - 39.3716985
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000836 — Dyer, Samuel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized); house porch. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

Indicate whether the property has historic integrity.) ______________________________________________________________________________ Summary Paragraph The Samuel Dyer Residence is a one-and-one-half story, Queen Anne-style house centrally located on the property that is bordered by Cantril Street and Second Street. The house has a side-gable roof with a cross-gable extension on the east side aligning with the face of the north side. There are two shed-roof additions on the south side and a gabled addition on the far east end (north side) of the house. There is a historic, hipped-roof porch on the west side and a hipped-roof, square, bay window on the south side. The dwelling has an ornately detailed Queen Anne-style porch on the west, facing a concrete sidewalk and picket fence that separates this property from the public sidewalk and Cantril Street. A curving concrete driveway is located near the east end of the Section 7 page 4 United States Department of the Interior National Park Service / National Register of Historic Places Registration Form NPS Form 10-900 OMB No.

## Match decision

Chosen GERS `b461771e-5599-479e-8b18-b78f82c4ee68` v2, score 34.2, dist 5.8 m,
area 118 m², sources OpenStreetMap, Microsoft ML Buildings. score 34.2 dist 5.8m area 118m2 margin 0.3.
Anchor = footprint ring vertex-mean (-104.8557508, 39.3716373), never the NRHP point [-104.85587900299998, 39.37169956400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.5×9.4 m block on footprint axes
   (u at 96.9°, front at +v), gable roof per nomination/photo.
2. Openings/features: 3 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; house porch.

Heights eave 6.8 m / total 10.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood/brick walls [0.7, 0.6, 0.48, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 16000836 Dyer, Samuel, House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: cross-gable, ornate hipped porch and square bay window missing from plain two-story block
footprintProblem: none
