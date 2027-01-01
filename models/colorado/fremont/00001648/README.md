---
nrhp_ref: 00001648
name: South Canon High School
state: colorado
county: fremont
city: Canon City
address: 1020 Park Ave.
gers_id: cb616023-e829-4da2-886b-a0a91e00e747
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.22910196000001
lat: 38.435282889999996
eave_height_m: 6.8
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001648.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001648.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001648
sculpt: sculpt.py
anchor:
  lon: -105.22910196000001
  lat: 38.435282889999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000065564a2aae4e5ac04966f50eb7374340f6c07dd3aa4e5ac013dd6921b7374340f0a485cbaa4e5ac0fdeec27bb3374340c2fe4696a74e5ac033a6608db3374340aabc789aa74e5ac0d9f80269b5374340b6251708a74e5ac02cf75d6cb53743406943b40ca74e5ac0726fd97cb7374340eb7a585ea84e5ac037b34c75b73743406e14596ba84e5ac09347814fbd3743407daf2138ae4e5ac0e717ca2ebd37434065564a2aae4e5ac04966f50eb7374340
  bbox:
  - -105.2293835
  - 38.4351649
  - -105.2289448
  - 38.4354648
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001648 — South Canon High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; school cross gables. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The school building is comprised of three levels—a partially below grade lower level with walls of regularly coursed rhyolite ashlar, an upper level of red brick laid in a running bond, and a half story within the hipped roof and its multiple dormers and gables. Dormers of various sizes and roof shapes pierce all four slopes of the main hipped roof. The rhyolite foundation walls are capped with a water table and a corbelled brick beltcourse encircles the building forming a sill course for the windows on the upper level. The dormer windows are multi-lights over two vertical lights. The gabled roof dormer windows have a raked upper sash that follows the roof slope and a portion of these raked upper sashes are covered with wood panels. A modern two-story building was constructed adjacent to its west side, while concrete sidewalks encircle the school building with large parking areas out front and at the rear.

## Match decision

Chosen GERS `cb616023-e829-4da2-886b-a0a91e00e747` v4, score 90.0, dist 0.0 m,
area 877 m², sources Microsoft ML Buildings. score 90.0 dist 0.0m area 877m2 margin 78.4.
Anchor = footprint ring vertex-mean (-105.22910196000001, 38.435282889999996), never the NRHP point [-105.22905639999999, 38.43532257000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.6×31.7 m block on footprint axes
   (u at 90.8°, front at +v), gable roof per nomination/photo.
2. Openings/features: 8 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney, dormers; school cross gables.

Heights eave 6.8 m / total 16.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick/stone walls [0.55, 0.4, 0.3, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 00001648 South Canon High School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3/4.5 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: hipped roof with dormers/gables and rhyolite lower level collapsed into plain steep gable
footprintProblem: none
