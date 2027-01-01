---
nrhp_ref: 84002349
name: Raddon, Samuel L., House
state: utah
county: summit
city: Park City
address: 325 Park Ave.
gers_id: aa59d69f-1eb1-4791-82de-ca2e28507b1f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49599613
lat: 40.64210955
eave_height_m: 7.0
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002349
anchor:
  lon: -111.49599613
  lat: 40.64210955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000eda98bcabcdf5bc035c9d9853052444016e1815cbddf5bc0b1cae08332524440d98e4e02c0df5bc0cfe9c3c4305244407ab7c370bfdf5bc053e8bcc62e524440eda98bcabcdf5bc035c9d98530524440
  bbox:
  - -111.4960943
  - 40.6420525
  - -111.4958979
  - 40.6421666
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Raddon, Samuel L., House (84002349)

## Evidence
2.5-story frame mansion 1901, truncated hip roof, irregular rectangular form, clipped northeast corner recessed for two-story porch wrapping corner to secondary north entrance, second-story porch spans facade, lathe-turned piers/balusters/spindle band/brackets, clipped second-story corners, decorative glass windows, dormer/gable in roof (Section 7 + photo: dark siding, tall chimney).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 29.2 (<34), 10.8 m, margin 4.8; 109.1 m2 / height 6.79 m fits 2.5-story mansion (candidate 3 is a 2410 m2 merged block, rejected by size).
Chosen footprint: GERS aa59d69f-1eb1-4791-82de-ca2e28507b1f (Overture 2026-12-16.0, version
2), area 109.1 m2, candidate score 29.2, distance 10.8 m.
Anchor is the footprint ring vertex-mean (-111.49599613, 40.64210955),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 7.0 m, total
10.15 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
dormer rebuilt wider/taller with paired windows and gable roof seated into the truncated hip; flat truncation cap slab added at the ridge; upper-porch balustrade/spindlework densified (21-baluster rails both levels, bracket row under the upper porch roof) and the clipped corner given a diagonal wall face. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Raddon, Samuel L., House (84002349)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 4, openings 3.5, features 4, materials 3.5, footprint-fit 2.5 (mean 3.50)
Verdict: HELD
Largest discrepancy: Truncated-hip/dormer silhouette is simplified and upper porch balustrade/spindlework is thin.
footprintProblem: unsure-match
Regression check: Two-storey open porches full scale, regular stacked openings, no floating; clipped corner reads.
Justification: 2.5-storey mansion mass, wrapping porches, dormer and dark siding match; score 29.2/margin 4.8 leaves identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Truncated-hip silhouette still simplified toward a pyramid; dormer and spindlework improved but remain coarse.
footprintProblem: unsure-match
Regression check: Vs stage 3: dormer wider/taller with paired windows, truncation cap and denser balustrade/brackets; two-storey porches open, no floating parts.
Justification: 2.5-storey mansion mass, wrapping two-storey porches, clipped corner, dormer and dark siding match. Identity-held (score 29.2, margin 4.8); cache does not prove identity, so HELD.
