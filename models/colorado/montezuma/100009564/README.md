---
nrhp_ref: 100009564
name: Exon & Rush Meat Market and Mercantile
state: colorado
county: montezuma
city: Dolores
address: 315 Central Ave.
gers_id: ce7fd3c2-a5d7-4b4f-9713-6661498aa372
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.50387975000001
lat: 37.47240725
eave_height_m: 3.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009564
sculpt: sculpt.py
anchor:
  lon: -108.50387975000001
  lat: 37.47240725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003a419b1c3e205bc050e09d7c7abc42403e963e7441205bc0c8444ab379bc4240c18eff0241205bc07786a92d75bc4240a5f78daf3d205bc0d09d60ff75bc42403a419b1c3e205bc050e09d7c7abc4240
  bbox:
  - -108.503995
  - 37.472326
  - -108.503765
  - 37.472488
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009564 — Exon & Rush Meat Market and Mercantile

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence none digitized. No judge scores claimed; awaiting independent judge.

## Evidence (none digitized; Section 7 read where digitized, photo sheet viewed where digitized)

No digitized nomination text retrieved; form inferred from building type (Exon & Rush Meat Market and Mercantile), footprint 18.2x15.4m and photo sheet where available. Inference flagged.

## Match decision

Chosen GERS `ce7fd3c2-a5d7-4b4f-9713-6661498aa372` v3, score 24.1, dist 15.9 m,
area 282 m², sources OpenStreetMap, Microsoft ML Buildings. score 24.1 dist 15.9m area 282m2 margin 9.6.
Anchor = footprint ring vertex-mean (-108.50387975000001, 37.47240725), never the NRHP point [-108.50412999999998, 37.47226500000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.2×15.4 m block on footprint axes
   (u at 8.8°, front at +v), gable roof per nomination/photo.
2. Openings/features: 5 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; .

Heights eave 3.6 m / total 8.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.86, 0.82, 0.74, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 100009564 Exon & Rush Meat Market and Mercantile

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2.5/2/3/3.5 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: no digitized evidence; generic steep-gable block with no mercantile storefront
footprintProblem: none
