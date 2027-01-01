---
nrhp_ref: 89000989
name: Marble High School
state: colorado
county: gunnison
city: Marble
address: 412 Main St.
gers_id: dd71c730-0829-440f-8ce1-2c1a398c93ce
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.19288648181818
lat: 39.07168588181818
eave_height_m: 6.8
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000989.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000989.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000989
sculpt: sculpt.py
anchor:
  lon: -107.19288648181818
  lat: 39.07168588181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000006d7f1dee59cc5ac0e87981a32e89434072c3efa65bcc5ac000bc4f9f2e8943401fc594a35bcc5ac0023e89192b894340e42549215acc5ac0553ce41c2b89434019c6dd205acc5ac03238efa42a89434043a44ba459cc5ac0c6f7c5a52a894340aee474a359cc5ac0731310ee29894340261eabef57cc5ac05cd141f229894340f17d16f057cc5ac014f131b32a8943407a67599c56cc5ac067ef8cb62a8943400f27309d56cc5ac01f3d8f9b2b894340275591c055cc5ac049bc3c9d2b8943401c34aac255cc5ac05f6864462e8943409e6eea4d56cc5ac036e9b6442e89434069ce554e56cc5ac0e2a2a4d12e894340686f95cc56cc5ac04de3cdd02e89434033cf00cd56cc5ac05fd8f5662f8943404a253ca157cc5ac0355948652f89434080c5d0a057cc5ac04db5bbac2e8943409704036358cc5ac024360eab2e89434062646e6358cc5ac0e22cdb3d2f89434037df88ee59cc5ac08f2e803a2f8943406d7f1dee59cc5ac0e87981a32e894340
  bbox:
  - -107.193094
  - 39.0715921
  - -107.1927339
  - 39.0717591
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000989 — Marble High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; school, entry tower porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

A "pattern-book" school similar to others of that era, the Marble High School exhibits Craftsman-style influences, which can be seen in the form of its overhanging eaves, "elephantine" marble porch piers, and nine-over-one windows. The Marble High School is a symmetrically-arranged, two-story, side-gabled, wood frame building with a raised marble foundation and a marble porch. The building footprint is U-shaped; the inset bay at the rear of the building leads to an entrance to the furnace room. Carved wooden brackets on each side of the top of the porch piers support the overhanging eaves of the porch roof. The foundation level of the building is constructed of similar laid stone. On top of the porch roof is a small, cupola-like bell tower.

## Match decision

Chosen GERS `dd71c730-0829-440f-8ce1-2c1a398c93ce` v2, score 51.2, dist 8.1 m,
area 440 m², sources OpenStreetMap, Microsoft ML Buildings. score 51.2 dist 8.1m area 440m2 margin 7.1.
Anchor = footprint ring vertex-mean (-107.19288648181818, 39.07168588181818), never the NRHP point [-107.19269484499995, 39.071577674000025].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.3×16.1 m block on footprint axes
   (u at 0.4°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 8 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; school, entry tower porch.

Heights eave 6.8 m / total 12.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.88, 0.85, 0.78, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 89000989 Marble High School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/3.5/4 = 3.10 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: U-plan, marble porch with elephantine piers and cupola bell tower barely read
footprintProblem: none
