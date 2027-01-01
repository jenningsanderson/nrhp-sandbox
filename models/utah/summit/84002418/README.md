---
nrhp_ref: 84002418
name: Wilkinson-Hawkinson House
state: utah
county: summit
city: Park City
address: 39 Sampson Ave.
gers_id: f2462642-f0a9-42fc-9c25-e44d7644a64c
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.49621685
lat: 40.6398818
eave_height_m: 3.8
total_height_m: 7.1499999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002418
anchor:
  lon: -111.49621685
  lat: 40.6398818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f605221c3df5bc0658ba4dde85144404f5ab8acc2df5bc0b49080d1e551444091dc50e7c0df5bc0d8c2876de651444062e2ea5bc1df5bc089bdab79e95144401f605221c3df5bc0658ba4dde8514440
  bbox:
  - -111.4962848
  - 40.639826
  - -111.4961489
  - 40.6399376
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Wilkinson-Hawkinson House (84002418)

## Evidence
1-story frame transitional pyramid/bungalow house c.1895-1910, gable roof sloping close to ground on south side, square form with recessed southeast corner forming porch, drop siding, broad roof, three-part horizontal windows on south side and facade, rear shed extension and freestanding shed attached by small roof section (Section 7 + photo: light siding, dark shingle roof).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 36.0, 4.0 m, margin 10.8, 98.7 m2 fits square transitional form + rear shed.
Chosen footprint: GERS f2462642-f0a9-42fc-9c25-e44d7644a64c (Overture 2026-12-16.0, version
2), area 98.7 m2, candidate score 36.0, distance 4.0 m.
Anchor is the footprint ring vertex-mean (-111.49621685, 40.63988180),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
7.1499999999999995 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
freestanding shed attached to the house by the documented small roof section on seated posts (no detached gap); recessed-corner porch strengthened with corner post, L-shaped rails, steps and trim band; three-part horizontal windows given their side lights. Held status unchanged pending re-judge.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Wilkinson-Hawkinson House (84002418)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3, openings 3, features 3, materials 3.5, footprint-fit 3.5 (mean 3.20)
Verdict: HELD
Largest discrepancy: Freestanding shed is detached with a gap instead of attached by small roof section; recessed-corner porch weak.
footprintProblem: none
Regression check: Square transitional mass full scale, openings regular, no floating parts (shed grounded but detached).
Justification: Gable-to-ground south slope, light siding and rear shed present, but mean below bar.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Shed connector roof is small and the shed walls are blank; gable-to-ground south slope is suggested rather than fully carried to grade.
footprintProblem: none
Regression check: Vs stage 3: shed now roof-linked on seated posts (verified az 90), recessed-corner porch post/rails/steps and three-part window side lights added; no floating parts, openings regular apart from painter X-diagonals.
Justification: Square transitional pyramid/bungalow form, broad gable, recessed-corner porch, light siding, rear shed and linked freestanding shed match Section 7/photo; identity not held and footprint clean, mean and all categories meet the bar.
