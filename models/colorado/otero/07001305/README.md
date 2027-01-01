---
nrhp_ref: 1835717
name: Adobe Stables, Arkansas Valley Fairgrounds
state: colorado
county: otero
city: Rocky Ford
address: 800 N 9th St.
gers_id: b8ac2a35-840d-49cb-9242-54ca37b36fd7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.71595475
lat: 38.059861
eave_height_m: 3.6
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001305
sculpt: sculpt.py
anchor:
  lon: -103.71595475
  lat: 38.059861
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ca1649bbd1ed59c0210725ccb407434094a12aa6d2ed59c0210725ccb4074340651d8eaed2ed59c02c47c8409e074340b2d47abfd1ed59c02c47c8409e074340ca1649bbd1ed59c0210725ccb4074340
  bbox:
  - -103.715984
  - 38.059517
  - -103.715926
  - 38.060205
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001305 — Adobe Stables, Arkansas Valley Fairgrounds

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized); four stable blocks, modelled block only. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

Name of Property__________________________________________ historic name Adobe Stables, Arkansas Valley Fairgrounds____[_______________ other names/site number Horse Sheds: SOT.478___________________________ 2. Date of Action Otero County/Colorado Adobe Stables, Arkansas Valley Fairgrounds Name of Property County/State 5. The Adobe Stables are located on the eastern edge of the fairgrounds. The Adobe Stables consist of four long, rectangular stable blocks that face each other across a large open space used for saddling and other race preparations (photo 4). Slightly pitched shed roofs, which slope towards the rear, cover the single-story, rectangular plan stable blocks (photo 6). City workers have capped the walls with concrete to stabilize them; wooden roof framing rests on the concrete.

## Match decision

Chosen GERS `b8ac2a35-840d-49cb-9242-54ca37b36fd7` v4, score 32.7, dist 7.3 m,
area 378 m², sources Microsoft ML Buildings. score 32.7 dist 7.3m area 378m2 margin 25.7.
Anchor = footprint ring vertex-mean (-103.71595475, 38.059861), never the NRHP point [-103.71606637599996, 38.059646626000074].

## Model / stages / palette / heights

1. Massing: footprint-rooted 75.9×5.0 m block on footprint axes
   (u at 89.9°, front at +v), shed roof per nomination/photo.
2. Openings/features: 9 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; four stable blocks, modelled block only.

Heights eave 3.6 m / total 4.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette adobe walls [0.62, 0.48, 0.34, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 07001305 Adobe Stables, Arkansas Valley Fairgrounds

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/3/3 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: only one of four stable blocks modelled and shed roof reads as open trough with sparse stall openings
footprintProblem: one-of-several
