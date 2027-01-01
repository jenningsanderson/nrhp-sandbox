---
nrhp_ref: 84002375
name: Wells, Hannah, House
state: utah
county: summit
city: Park City
address: 1103 Woodside Ave.
gers_id: 9f0f0214-56b0-4a02-b4c7-5bb7c9825a56
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.5022789
lat: 40.64988865
eave_height_m: 3.9
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002375
anchor:
  lon: -111.5022789
  lat: 40.64988865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000356a74bd23e05bc07143e7902f534440941051f124e05bc063192ce631534440101258ef26e05bc035875a892f534440b16b7bbb25e05bc042b115342d534440356a74bd23e05bc07143e7902f534440
  bbox:
  - -111.5023764
  - 40.649817
  - -111.5021814
  - 40.6499603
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
# Wells, Hannah, House (84002375)

## Evidence
1-story frame T/L cottage by addition c.1892 (cross-wing added to hall-and-parlor house), gable roofs with slight bump at join, porch spanning east side of stem-wing on tapering squared piers with straight-post balustrade and simple pediment on porch roof, stem-wing facade retains hall-and-parlor arrangement door centred between two windows (Section 7 + photo: dark cross-wing, light stem-wing, picket fence).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 37.0, 3.0 m, margin only 2.1 over candidate 1; 130.2 m2 fits T/L-by-addition.
Chosen footprint: GERS 9f0f0214-56b0-4a02-b4c7-5bb7c9825a56 (Overture 2026-12-16.0, version
2), area 130.2 m2, candidate score 37.0, distance 3.0 m.
Anchor is the footprint ring vertex-mean (-111.50227890, 40.64988865),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.35 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
documented dark cross-wing / light stem-wing contrast restored: wall baseColorFactor darkened for the cross-wing and the stem-wing re-faced in light trim siding with its door-between-windows rhythm re-cut; porch pediment rebuilt larger with trim gable panel and round window, tapering pier bases added. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Wells, Hannah, House (84002375)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3.5, features 3, materials 2.5, footprint-fit 2.5 (mean 3.00)
Verdict: HELD
Largest discrepancy: Uniform grey-green walls lose documented dark cross-wing/light stem-wing contrast; porch pediment weak.
footprintProblem: unsure-match
Regression check: T/L-by-addition silhouette full scale, open stem porch, door-between-windows rhythm, no floating.
Justification: Form and porch match photo; margin 2.1 keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Dark cross-wing/light stem-wing contrast is restored, but the stem wall shows triangular colour patches and the porch pediment remains small.
footprintProblem: unsure-match
Regression check: Vs stage 3: contrast, larger pediment with round window and tapering pier bases added; triangular patches are largely painter sort over re-faced panels, porch open, door-between-windows rhythm reads.
Justification: T/L-by-addition form and stem porch match photo. Identity-held (margin 2.1); cache does not prove identity, so HELD.
