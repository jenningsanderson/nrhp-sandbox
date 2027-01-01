---
nrhp_ref: '92000898'
name: Southern Methodist Church Building
state: west-virginia
county: upshur
city: Buckhannon
address: 81 W. Main St.
gers_id: f03acd41-026a-40c8-a22c-ef7c594e31b9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.233560275
lat: 38.99342045
eave_height_m: 4.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000898
anchor:
  lon: -80.233560275
  lat: 38.99342045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c5e7a969f20e54c0ea9f96d52a7f4340a17ebcfcf30e54c0f106e286297f4340a12534eef20e54c04c8c65fa257f434008399446f10e54c0c8a71144277f4340c5e7a969f20e54c0ea9f96d52a7f4340
  bbox:
  - -80.2336418
  - 38.9933465
  - -80.2334763
  - 38.9934947
publishable: false
footprint_problem: tower
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000898 — Southern Methodist Church Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, fix round after stage-4 judge, pending re-judge).

## Evidence

One-story weatherboard Greek Revival/Gothic church 45x33 ft, gable roof, 3 Gothic windows each side, front double doors with Gothic window above, quatrefoil in front gable, 1891 vestibule and 3-story 8x10 ft bell tower, sandstone foundation. Photo1 front SE elevation: white siding, steep gable, square flat-capped tower at front corner, pointed-arch entrance porch.

## Match decision

Point-in-footprint score 90, 128 m2 rectangle = main block; tower/vestibule not separately traced, modelled within front corner of footprint, flagged.
Anchor = footprint ring vertex-mean (-80.233560275, 38.99342045),
never the NRHP point [-80.23354686999994, 38.99344919400005]. Footprint 127.7 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 9.5 m from nomination
description + photo proportion; Overture height 5.584790229797363 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix round (WV4a HELD)

Applied JUDGE.md fix instructions: taller/narrower flat-capped tower, separate vestibule, front Gothic window clear above porch roof, centred quatrefoil, tower Gothic openings, dentils/return cornice. `rounds/stage-5.gltf` = `candidate.gltf`; render `rounds/render-stage-5.png`. Status remains held pending independent re-judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 92000898 Southern Methodist Church Building

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (one-story weatherboard 45x33 ft Greek Revival church, gable roof, 3 Gothic windows each side, front double doors with Gothic window above, quatrefoil in front gable, 1891 vestibule and 3-story 8x10 ft bell tower, sandstone foundation), photos sheet (white siding, steep gable, flat-capped square tower at front corner rising to about ridge height, pointed-arch entrance porch), render-92000898.png inspected; geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Steep gabled nave and front-corner tower read; tower is too low/squat versus photo and front gable triangle floats as a separate plane under an over-deep roof. |
| Openings/bays | 3.0 | Three Gothic side windows present; front Gothic window above doors collides with entrance-porch roof and quatrefoil is a plain disc. |
| Features | 3.0 | Tower, porch, quatrefoil present; dentils/return cornice, tower Gothic openings and porch bargeboard detail token or overlapping. |
| Materials/color | 3.5 | White weatherboard and dark roof correct; foundation/trim barely distinct. |
| Footprint fit | 3.0 | Score-90 point-in-footprint 127.7 m2 main block; tower/vestibule not separately traced and are modelled inside the front corner. |

Final scores: 3.5/3.0/3.0/3.5/3.0 = 3.20
Verdict: HELD
Largest discrepancy: The 3-story bell tower reads too low and the front Gothic window/porch assembly overlaps, weakening the documented front elevation.

Specific fix instructions:
- Raise/narrow tower toward photo proportion (cap near ridge), keep flat cap; separate vestibule volume from nave front.
- Move front Gothic window clear above porch roof, centre quatrefoil in gable, add porch pointed-arch trim without intersecting geometry.
- Regression/detail pass: side Gothic rhythm regular, no irregular-window regression; silhouette is tower+gable, no spire/statue error. No prior judged round.

footprintProblem: tower/vestibule not separately traced in 127.7 m2 footprint; modelled within front corner, anchor unverified

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv4 nomination Section 7/photos, rounds/render-stage-5.png. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (taller/narrower flat-capped tower and separate vestibule now read, but cap still below ridge/photo proportion and nave roof remains over-deep); Openings/bays 3.5 (3 Gothic side windows, front Gothic window clear above porch, centred quatrefoil; door/porch triangles still collide); Features 3.5 (tower Gothic openings, dentils/return cornice present, porch bargeboard token); Materials/color 3.5 (white weatherboard/dark roof correct, foundation/trim low contrast); Footprint fit 3.0 (127.7 m2 main block, tower/vestibule inside front corner). Regression: side Gothic rhythm regular, tower+gable silhouette, no spire/statue error.

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Tower cap still below photo/ridge proportion and over-deep nave roof dominates the front elevation.
footprintProblem: tower/vestibule not separately traced in 127.7 m2 footprint; modelled within front corner, anchor unverified
