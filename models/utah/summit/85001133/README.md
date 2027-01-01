---
nrhp_ref: 85001133
name: Hewlett, Verner O., Ranch House
state: utah
county: summit
city: Woodland
address: Off UT 35
gers_id: 06a5022c-242e-400b-b690-515ca00f5852
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.16412015
lat: 40.5541544
eave_height_m: 4.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001133
anchor:
  lon: -111.16412015
  lat: 40.5541544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000052b06b2082ca5bc01be1a3b4ed464440bedc274781ca5bc0ab2bfa9eec46444059be2ec37fca5bc0200e6d5bef464440ee91729c80ca5bc091c31671f046444052b06b2082ca5bc01be1a3b4ed464440
  bbox:
  - -111.1641923
  - 40.5540961
  - -111.164048
  - 40.5542127
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Hewlett, Verner O., Ranch House (85001133)

## Evidence
1.5-story log ranch house 1929-30, concrete foundation, hip roof over main block with gable dormers on north+south slopes, large gable-roof crosswing on east elevation with large multi-pane picture window (added c.1930), smaller gable crosswing projecting south from southeast corner, front entrance on south facade, cobblestone chimney on south roof slope, horizontal flattened logs with ends extending 8-12 in beyond corners; contributing guest house to south not modelled (Section 7 + photo: log walls, snow hip roof, stone chimney).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted by nearest convergence but identity held: score 17.4, 22.6 m (within 25 m), but 69.1 m2 trace is small for main house + crosswings and larger traces 53-105 m south may be guest house/outbuildings of the ranch complex; documented main house modelled at scale centred on candidate 0, guest house flagged not modelled.
Chosen footprint: GERS 06a5022c-242e-400b-b690-515ca00f5852 (Overture 2026-12-16.0, version
4), area 69.1 m2, candidate score 17.4, distance 22.6 m.
Anchor is the footprint ring vertex-mean (-111.16412015, 40.55415440),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.2 m, total
7.9 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain stone texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
log construction made legible: horizontal log-course bands on the main elevations and protruding log ends stacked at the corners; dormers rebuilt as solid gabled volumes with larger windows; cobblestone chimney rebuilt full scale with stone-course bands; picture-window mullions added. Trace is too small for the documented house+crosswings and cannot be enlarged — documented main house modelled at scale centred on it; identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Hewlett, Verner O., Ranch House (85001133)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3, features 3.5, materials 3, footprint-fit 2 (mean 3.00)
Verdict: HELD
Largest discrepancy: 69.1 m2 trace too small for main house plus crosswings; dormers are flat roof panels, log ends/texture absent.
footprintProblem: too-small
Regression check: Hip-plus-crosswing silhouette full scale, picture window regular, chimney grounded, no floating.
Justification: Log colour, hip roof, crosswings, picture window and stone chimney present; weak score/trace keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: 69.1 m2 trace is too small for main house plus crosswings; dormers and log ends improved but picture-window/log texture remain coarse.
footprintProblem: too-small
Regression check: Vs stage 3: log-course bands, protruding corner log ends, solid gabled dormers, stone-banded chimney and picture-window mullions added; hip-plus-crosswing silhouette full scale, no floating (diamond in picture window is painter sort).
Justification: Log colour, hip roof, crosswings, picture window and stone chimney present. Identity-held (score 17.4, small trace); cache does not prove identity, so HELD.
