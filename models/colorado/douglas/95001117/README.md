---
nrhp_ref: 95001117
name: Louviers Village Club
state: colorado
county: douglas
city: Louviers
address: Jct. of Louviers Blvd. and First St.
gers_id: 6a37dadc-e019-48ef-8c03-d1e13dcdd793
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.00678978
lat: 39.47612495
eave_height_m: 6.8
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001117
sculpt: sculpt.py
anchor:
  lon: -105.00678978
  lat: 39.47612495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006cb64d4c72405ac0528d4de1f7bc4340a2ccabdf71405ac0a4aa09a2eebc4340af0ad46270405ac0b515fbcbeebc4340f0106b9670405ac03025372ff3bc4340e596fb896f405ac08956934cf3bc43403234434f6f405ac080d4264eeebc434034f8fbc56c405ac056b19d94eebc434016b13ed46c405ac00856d5cbefbc4340da7ee8386d405ac0799bedc0efbc4340330c699e6d405ac0990b0165f8bc43406cb64d4c72405ac0528d4de1f7bc4340
  bbox:
  - -105.0069762
  - 39.4760225
  - -105.006639
  - 39.4763304
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001117 — Louviers Village Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; village club dormers, chimney. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The building consists of a one and one-half story gabled-roof mass with hipped-roof extension; this forms the primary part or "main" building (approximately 4,260 square feet). A one-story wing (approximately 1,630 square feet), lies parallel to the main building and is attached to it by a covered walkway. The Village Club design reflects the Craftsman style2 , with dominant steeplypitched (approximately 45 degrees) gables, multi-level eaves, large exterior chimney, and multiple gabled roof dormers. The building facade features plain wood shingles and stucco cladding. In both the main building and the wing, a gable-roofed mass is set cross-wise to a hipped-roof extension. The building's foundation consists of poured concrete walls and monolithic concrete piers.

## Match decision

Chosen GERS `6a37dadc-e019-48ef-8c03-d1e13dcdd793` v2, score 31.7, dist 8.3 m,
area 723 m², sources OpenStreetMap, Microsoft ML Buildings. score 31.7 dist 8.3m area 723m2 margin 27.2.
Anchor = footprint ring vertex-mean (-105.00678978, 39.47612495), never the NRHP point [-105.00705018699995, 39.476060621000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.1×24.0 m block on footprint axes
   (u at 94.1°, front at +v), gable roof per nomination/photo.
2. Openings/features: 9 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; village club dormers, chimney.

Heights eave 6.8 m / total 15.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stucco/wood walls [0.88, 0.84, 0.74, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 95001117 Louviers Village Club

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/3/2/3/3 = 2.60 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: main mass, parallel wing, covered walkway, dormers and large chimney collapsed into single huge gable
footprintProblem: too-big
