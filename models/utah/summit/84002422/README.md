---
nrhp_ref: 84002422
name: Wilson-Shields House
state: utah
county: summit
city: Park City
address: 139 Park Ave.
gers_id: 6e01e046-7ae3-4c35-b0cb-7f5eea9ed8a5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49504472
lat: 40.6403612
eave_height_m: 6.2
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002422
anchor:
  lon: -111.49504472
  lat: 40.6403612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d12346cfaddf5bc0512bf125f9514440235ee85bb0df5bc05e3b0785f75144406b8313d1afdf5bc047753a90f55144404ee90544addf5bc03a652431f7514440d12346cfaddf5bc0512bf125f9514440
  bbox:
  - -111.4951391
  - 40.6403065
  - -111.4949503
  - 40.6404159
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Wilson-Shields House (84002422)

## Evidence
Two-story frame T/L-plan house c.1889 by addition (two-story cross-wing added to 1.5-story hall-and-parlor stem-wing, differing roof heights), gable roofs, one-story rear shed extension on southwest corner, porch on slender piers spanning east side of stem-wing with north corner enclosed as vestibule after 1900, two windows per story on cross-wing gable end (2-over-2 above, 1-over-1 below), two square single-pane windows over stem-wing porch roof, second-story door in north wall (Section 7 + photo: light siding).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 39.0, 1.0 m, margin only 3.0 over candidate 1 (candidate 3 is Urie 84002366's footprint in this tranche, rejected); 102.2 m2 fits two-story T/L.
Chosen footprint: GERS 6e01e046-7ae3-4c35-b0cb-7f5eea9ed8a5 (Overture 2026-12-16.0, version
2), area 102.2 m2, candidate score 39.0, distance 1.0 m.
Anchor is the footprint ring vertex-mean (-111.49504472, 40.64036120),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.2 m, total
9.35 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
two square single-pane windows built over the stem-wing porch roof (upper stem facade re-panelled so the square rhythm reads); second-storey north door built full scale with balcony slab and rail; enclosed vestibule corner of the stem porch panelled with its window. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Wilson-Shields House (84002422)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 4, openings 3.5, features 3.5, materials 3.5, footprint-fit 2.5 (mean 3.40)
Verdict: HELD
Largest discrepancy: Square windows over stem porch and second-storey north door are weakly legible.
footprintProblem: unsure-match
Regression check: Differing-height T/L silhouette full scale, open stem porch, stacked cross-wing rhythm, no floating.
Justification: Two-storey cross-wing, stem porch, rear shed and light siding match; margin 3.0 keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Square windows over the stem porch and second-storey north door are present but small; north door balcony is weakly legible.
footprintProblem: unsure-match
Regression check: Vs stage 3: square-window rhythm re-panelled, north door with balcony slab/rail and enclosed vestibule corner added; differing-height T/L, open stem porch, stacked cross-wing rhythm.
Justification: Two-storey cross-wing, stem porch, rear shed and light siding match. Identity-held (margin 3.0); cache does not prove identity, so HELD.
