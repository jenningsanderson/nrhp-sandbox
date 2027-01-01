---
nrhp_ref: 84002362
name: Sutton, Ephraim D. and William D., House
state: utah
county: summit
city: Park City
address: 713 Norfolk St.
gers_id: b5502cbb-a613-4909-a791-dad46b6dbd5f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.4999343
lat: 40.64634387
eave_height_m: 6.6
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002362
anchor:
  lon: -111.4999343
  lat: 40.64634387
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000e88f1fe0ffdf5bc0b7d5ac33be5244402ff42d1801e05bc0c3f92f6bbd5244407778190f00e05bc0a1d398b5b95244407705ecb4ffdf5bc0bf767aefb9524440182e6123ffdf5bc02b33a5f5b75244409652e119fedf5bc0425bcea5b85244407839364cfedf5bc0c5c32055b9524440f6ea88e8fcdf5bc0240ed940ba5244409067976ffddf5bc04ce37217bc524440b4999e0bfedf5bc0cad644b0bb524440191af44afedf5bc04668ba8dbc5244408a1755d0fedf5bc03ad4a535bc5244405a379490fedf5bc0be423058bb52444018004ffffedf5bc094675e0ebb52444036ba394bffdf5bc0f3df281ebc524440d755dc13ffdf5bc05e4e6441bc524440ad32535affdf5bc0f34fba3ebd5244400c97b091ffdf5bc087e17e1bbd524440e88f1fe0ffdf5bc0b7d5ac33be524440
  bbox:
  - -111.5000668
  - 40.646239
  - -111.4998113
  - 40.6464295
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Sutton, Ephraim D. and William D., House (84002362)

## Evidence
Two-story frame mansion, originally T/L cottage c.1890 expanded 1900-1907, combination gable+gambrel roofs: central gable section with gambrel sections projecting from sides, gable-roof bay centred on facade with enclosed second-story porch lined with windows over open first-floor porch on lathe-turned piers with brackets/straight-post balustrade, door+broad single-pane transom window from porch, paired windows with ornate pedimental head under south gambrel, broad three-part bay with low hip roof under north gambrel (Section 7 + photo: dark siding, white trim).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 35.2, 4.8 m, margin 9.6, 203.6 m2 fits expanded mansion form.
Chosen footprint: GERS b5502cbb-a613-4909-a791-dad46b6dbd5f (Overture 2026-12-16.0, version
2), area 203.6 m2, candidate score 35.2, distance 4.8 m.
Anchor is the footprint ring vertex-mean (-111.49993430, 40.64634387),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.6 m, total
10.35 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
gambrel side sections made legible with trim break-bands along both gambrel knees of each section, pedimental heads over the paired south windows, and a low hip cap over the broad north three-part bay; enclosed upper-porch window rhythm densified. Oversize 203.6 m2 trace cannot be shrunk without breaking the documented expanded-mansion massing — documented building modelled within it, held status unchanged.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Sutton, Ephraim D. and William D., House (84002362)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint-fit 2.5 (mean 3.30)
Verdict: HELD
Largest discrepancy: Model spreads over an oversize 203.6 m2 trace; gambrel side sections read weakly against central gable.
footprintProblem: too-big
Regression check: Enclosed upper porch over open lower porch is correct and full scale; bay rhythm regular, no floating.
Justification: Central gable, glazed upper porch, side bay and dark siding match, but footprint fit below bar.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Model spreads over the oversize 203.6 m2 trace; gambrel side sections still read weakly against the steep central gable.
footprintProblem: too-big
Regression check: Vs stage 3: gambrel knee break-bands, pedimental heads, north bay hip cap and denser enclosed upper-porch rhythm; enclosed upper over open lower porch correct, no regression.
Justification: Central gable, glazed upper porch, side bay and dark siding match, but footprint-fit is below the PASS bar, so HELD.
