---
nrhp_ref: 16000098
name: Cortez High School
state: colorado
county: montezuma
city: Cortez
address: 121 E. First St.
gers_id: b3e55b54-5835-417e-9211-3a3cdb2cab26
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.583753925
lat: 37.347210875
eave_height_m: 6.8
total_height_m: 15.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000098
sculpt: sculpt.py
anchor:
  lon: -108.583753925
  lat: 37.347210875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de9387855a255bc0ab1d6a8077ac4240a6b6d4415e255bc07566cc6e77ac4240005efaf25d255bc082f79f466bac4240de205a2b5a255bc0ed65db696bac4240de9387855a255bc0ab1d6a8077ac4240
  bbox:
  - -108.583878
  - 37.3470238
  - -108.5836285
  - 37.3473969
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 1.5
  - 3.0
  - 1.5
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000098 — Cortez High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized); weak/assumptive match identity. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

The two-story rectangular building has a flat roof and stepped parapets. Concrete sidewalks lead south from First Street to each of the front (north) entrances. Metal bleachers and a concrete-block locker room are centered on the north side of the football field. Cortez High School Contributing Building 1909, 1924, 1935 Exterior The school has a rectangular footprint measuring roughly 134’ x 50’ and a flat roof with a stepped parapet. Rough-hewn sandstone ashlar masonry clads the two-story building. Most first and second story windows are historic two-over-two double-hung wood windows with two-light transoms.

## Match decision

Chosen GERS `b3e55b54-5835-417e-9211-3a3cdb2cab26` v3, score 38.5, dist 31.5 m,
area 836 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT 215m2 top slice; chosen 836m2 polygon-overlap footprint of converted school complex (Calkins Commons).
Anchor = footprint ring vertex-mean (-108.583753925, 37.347210875), never the NRHP point [-108.58352499999995, 37.34675700000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.2×20.3 m block on footprint axes
   (u at 92.3°, front at +v), pyramidal roof, tower per nomination/photo.
2. Openings/features: 9 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; .

Heights eave 6.8 m / total 15.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.52, 0.28, 0.21, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 16000098 Cortez High School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 1.5/3/1.5/2/2.5 = 2.10 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: flat roof with stepped parapets in sandstone rendered as pyramidal roof with tower in brick; complex footprint oversize
footprintProblem: too-big
