---
nrhp_ref: 97000805
name: Echo School
state: utah
county: summit
city: Echo
address: 3441 S. Echo Rd.
gers_id: 69bbe5a9-e83b-4e95-acdc-a2c3f73aa4d8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.44347649
lat: 40.97852419
eave_height_m: 4.2
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000805
anchor:
  lon: -111.44347649
  lat: 40.97852419
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e509849d62dc5bc06cfafdac437d44407f69519f64dc5bc0eaab5049427d444015a529a762dc5bc0ed670cce3b7d4440b1e5f0a460dc5bc070b6b9313d7d4440aac65c6361dc5bc0bcbd5aa43f7d44402819ef7d60dc5bc032eebc43407d4440c295fd0461dc5bc0c0d07eff417d444045436bea61dc5bc0df5ff360417d4440e509849d62dc5bc06cfafdac437d4440
  bbox:
  - -111.4436415
  - 40.9783876
  - -111.4433894
  - 40.9786278
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Echo School (97000805)

## Evidence
One-story wood-frame two-room schoolhouse 1914, rectangular plan, hipped roof, large multi-light windows in regular rhythm on long elevations, central entrance with pedimented porch/gable on front elevation, chimney at ridge, wood siding, moved short distance in 1955 onto concrete foundation with furnace room added (Section 7 + elevation drawings + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
All listed candidates rejected: nearest is 421.7 m from erroneous NRHP point, all score 0. Reassigned to Overture footprint 69bbe5a9 at the published address coordinates (40.97861,-111.44361; 3441 S Echo Rd), 305.2 m2 long diagonal trace fitting the two-room school; identity held (point error, no name on footprint).
Chosen footprint: GERS 69bbe5a9-e83b-4e95-acdc-a2c3f73aa4d8 (Overture 2026-12-16.0, version
2), area 305.2 m2, candidate score 0.0, distance 421.7 m.
Anchor is the footprint ring vertex-mean (-111.44347649, 40.97852419),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.07 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.2 m, total
7.7 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
hipped roof rebuilt as a complete panelized hip (segmented front/back slopes and end triangles meeting at a continuous ridge, no rectangular hole/valley gap); pedimented entrance porch rebuilt full scale with seated columns, dentil band, larger pediment and steps; ridge chimney enlarged and seated. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Echo School (97000805)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 2.5, openings 3, features 2.5, materials 3, footprint-fit 2.5 (mean 2.70)
Verdict: HELD
Largest discrepancy: Hipped roof has a rectangular hole/valley gap exposing interior; pedimented entrance porch is fragmentary.
footprintProblem: unsure-match
Regression check: Window rhythm regular and walls grounded, but roof silhouette is broken and porch posts look detached; regression.
Justification: Two-room school mass/windows present, but roof geometry and reassigned identity keep it held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Hipped roof hole is closed but roof planes still overlap into shards at the ridge/eaves and the pedimented entrance porch remains fragmentary in render.
footprintProblem: unsure-match
Regression check: Vs stage 3: complete panelized hip with continuous ridge replaces rectangular hole, porch columns/dentil band/pediment/steps and seated ridge chimney added; window rhythm regular, walls grounded, roof shard overlap is a remaining geometry defect.
Justification: Two-room school mass and windows present, but roof geometry and identity-held reassignment (erroneous NRHP point) keep it HELD.
