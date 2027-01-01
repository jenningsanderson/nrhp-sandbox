---
nrhp_ref: 86000201
name: Canon City Downtown Historic District (Boundary Increase)
state: colorado
county: fremont
city: Canon City
address: 602 Macon Ave.
gers_id: 9de1acee-65bf-4bbb-af5a-09b5542c4951
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.236417125
lat: 38.44335385
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000201
sculpt: sculpt.py
anchor:
  lon: -105.236417125
  lat: 38.44335385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000129ac9dc214f5ac0015b142cc4384340faade7b5234f5ac031b7d672c238434078c1960d214f5ac041f33977bb3843405b0de4341f4f5ac010977730bd384340129ac9dc214f5ac0015b142cc4384340
  bbox:
  - -105.2365546
  - 38.443221
  - -105.2362797
  - 38.4434867
publishable: false
footprint_problem: one-of-several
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

# 86000201 — Canon City Downtown Historic District (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; apartment building dormers, balcony. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The structures are largely two-story, masonry which reflect the town f s economic growth during the late 19thearly 20th century era. The southern half of the : 'building dates to 1900-1901 and first appeared as a two-story, square brick structure with a natural stone foundation. The exterior was embellished with a masonry stringcourse delineating its first floor and decorative brickwork along the second story elevation.This initial construction included double-hung windows of varying sizes, headed with arched, corbeled radiating voussoirs of a darker brick. Additionally two bay windows were located on the north and south elevations. The roof was hipped with four hipped dormer windows extending from each of the roof planes. The addition matched the original building in masonry detailing, sandstone window trim and sawn wood porch ornamentation.

## Match decision

Chosen GERS `9de1acee-65bf-4bbb-af5a-09b5542c4951` v2, score 34.9, dist 5.1 m,
area 315 m², sources OpenStreetMap, Microsoft ML Buildings. score 34.9 dist 5.1m area 315m2 margin 1.4.
Anchor = footprint ring vertex-mean (-105.236417125, 38.44335385), never the NRHP point [-105.23659916199995, 38.44346362500005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.5×11.4 m block on footprint axes
   (u at 121.0°, front at +v), hip roof per nomination/photo.
2. Openings/features: 8 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, dormers; apartment building dormers, balcony.

Heights eave 6.8 m / total 10.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.55, 0.38, 0.3, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 86000201 Canon City Downtown Historic District (Boundary Increase)

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: district building hip dormers, bay windows and balconies barely read on steep plain hip
footprintProblem: one-of-several
