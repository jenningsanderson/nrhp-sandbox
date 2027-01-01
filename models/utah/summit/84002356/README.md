---
nrhp_ref: 84002356
name: Snyder, Wilson I., House
state: utah
county: summit
city: Park City
address: 1010 Woodside Ave.
gers_id: e1e27889-457f-444c-b66d-819dbfebea06
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.50107883
lat: 40.64919002
eave_height_m: 3.8
total_height_m: 7.1499999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002356
anchor:
  lon: -111.50107883
  lat: 40.64919002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009e4720b910e05bc011fba99619534440bc18141711e05bc0a5ceed6f1a5344409795815e13e05bc053f06f2b185344400e1137a712e05bc08f842282165344409e8c3bef10e05bc00b2a0538185344400940924811e05bc0a6023807195344409e4720b910e05bc011fba99619534440
  bbox:
  - -111.5011822
  - 40.6491244
  - -111.5010207
  - 40.6492443
publishable: false
footprint_problem: unsure-match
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Snyder, Wilson I., House (84002356)

## Evidence
1-story frame T/L cottage c.1880, gable roofs, porch originally spanning west side of stem-wing enclosed within historic period with matching siding and compatible windows, small 1-over-1 window centred over two windows on cross-wing gable end, door off enclosed porch into south side of cross-wing, large single-pane window on stem-wing, shed-roof rear extension added 1889-1900 (Section 7 + photo: dark siding, glazed enclosed porch).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 explicitly rejected: 721.6 m2 point-in trace named 'Alpine Shadows' is a merged condominium block, not this cottage. Reassigned to candidate 1 (82.8 m2, 4.8 m, score 35.2) by nearest/size convergence; identity held (reassignment; candidate 2 is Hansen 84002274 claimed in SU-2). House confirmed extant landmark at 1010 Woodside (2026 rehab approval).
Chosen footprint: GERS e1e27889-457f-444c-b66d-819dbfebea06 (Overture 2026-12-16.0, version
1), area 82.8 m2, candidate score 35.2, distance 4.8 m.
Anchor is the footprint ring vertex-mean (-111.50107883, 40.64919002),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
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
enclosed porch re-faced as documented: matching siding wall panels (front and both ends) with three individual compatible windows and corner posts, replacing the solid black glazed panel; large single-pane stem-wing window enlarged. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Snyder, Wilson I., House (84002356)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 2.5, features 3, materials 3.5, footprint-fit 2.5 (mean 3.00)
Verdict: HELD
Largest discrepancy: Enclosed porch is one solid black glazed panel instead of siding with compatible individual windows.
footprintProblem: unsure-match
Regression check: T/L silhouette and cross-wing rhythm sound, no floating; enclosed porch is not open (correct) but over-glazed.
Justification: Cross-wing/stem-wing, gable roofs and rear shed match; reassignment from merged condominium trace keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Enclosed porch is now siding with three windows but its roof/wall junction is still heavy and the cross-wing gable window rhythm is coarse.
footprintProblem: unsure-match
Regression check: Vs stage 3: solid black glazed porch panel replaced by siding panels with individual compatible windows and corner posts; enclosed porch correctly not open, no regression.
Justification: T/L cottage, gable roofs, enclosed stem porch and rear shed match Section 7/photo. Identity-held (reassignment from merged condominium trace); cache does not prove identity, so HELD.
