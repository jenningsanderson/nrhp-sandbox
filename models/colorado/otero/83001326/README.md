---
nrhp_ref: 83001326
name: Rourke, Eugene, House
state: colorado
county: otero
city: La Junta
address: 619 Carson St.
gers_id: 42d24e3c-8744-4006-b078-e5460e2d8bc3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.54800126
lat: 37.98214934
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001326
sculpt: sculpt.py
anchor:
  lon: -103.54800126
  lat: 37.98214934
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f19b679112e359c044aff5fbb4fd424068fd778e12e359c08528ba89b5fd42406ec383c110e359c014b58f70b5fd4240d4e7b4b810e359c0a2693f08b7fd424056ac2bb011e359c0f062ab15b7fd42401bf09ea811e359c0137b0d66b8fd4240449ac29412e359c0cbb4a272b8fd4240917c259012e359c0e30ade46b9fd424067af88ab14e359c03c3c3a64b9fd4240780371c314e359c032a0281ab5fd4240f19b679112e359c044aff5fbb4fd4240
  bbox:
  - -103.5481423
  - 37.9820857
  - -103.5478956
  - 37.9822202
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001326 — Rourke, Eugene, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; two-story portico, turret. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Description Condition excellent good deteriorated XX fair unexposed ruins Check one unaltered XX altered Check one _XX original site moved date Describe the present and original (iff known) physical appearance The Rourke House, constructed in 1898, is a two-story brick structure combining late Victorian with Colonial Revival elements. The residence sits on four corner lots (each lot 25 feet by 140 feet) on a lawn among many ash trees. On the alley, to the rear (east) of the house is a small building of around 1920 construction now used for storage,! The front (west) facade retains its original two-story portico which extends over the first and second floor central doorways. Above the two-story porch is a railing which runs across the later central gable. Originally the front section of the hipped roof displayed a double gable decorated with swags, which was later replaced with a single gable when the third floor was converted into an apartment.2 A door was placed in the gable, flanked by windows.

## Match decision

Chosen GERS `42d24e3c-8744-4006-b078-e5460e2d8bc3` v4, score 34.0, dist 6.0 m,
area 242 m², sources Microsoft ML Buildings. score 34.0 dist 6.0m area 242m2 margin 11.0.
Anchor = footprint ring vertex-mean (-103.54800126, 37.98214934), never the NRHP point [-103.54803633699998, 37.98203255100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.9×12.8 m block on footprint axes
   (u at 178.0°, front at +v), hip roof, tower per nomination/photo.
2. Openings/features: 5 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; two-story portico, turret.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.5, 0.26, 0.2, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 83001326 Rourke, Eugene, House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/3/4.5 = 3.10 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: two-story portico reduced to token one-story canopy; turret and central gable/balcony missing
footprintProblem: none
