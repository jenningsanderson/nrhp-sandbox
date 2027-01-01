---
nrhp_ref: 84002378
name: Wilcocks, Walter and Ann, House
state: utah
county: summit
city: Park City
address: 363 Park Ave.
gers_id: 6ba93dae-9e74-4ddb-b434-674c3b792430
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49633216
lat: 40.64272321
eave_height_m: 4.0
total_height_m: 7.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002378
anchor:
  lon: -111.49633216
  lat: 40.64272321
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006d5c5a68c2df5bc07d5fb76345524440fbce8a03c3df5bc0b2f677b64752444054f71274c5df5bc0a6f2d13d4652444054b2f73dc5df5bc0a1d9756f45524440e22428d9c5df5bc018c85812455244406c98a1f1c4df5bc0bb41599d41524440a801de5dc2df5bc04ffbf72a43524440ae79faadc2df5bc019e2fd5d4452444078d6c974c3df5bc0f5dd08e643524440c6fd47a6c3df5bc0efbe74a4445244406d5c5a68c2df5bc07d5fb76345524440
  bbox:
  - -111.4964507
  - 40.6426274
  - -111.4962382
  - 40.6428135
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Wilcocks, Walter and Ann, House (84002378)

## Evidence
1-story frame true pyramid house c.1898, truncated pyramid roof, square plan, symmetrical facade door slightly off-centre between paired windows with Victorian grooved moldings/corner blocks, ornate shed-roof porch on lathe-turned piers with jigsaw frieze, pediment projection over entrance bay, brackets and teardrop band, rear shed extension and small north side extension both pre-1900 in matching drop siding (Section 7 + photo: white siding, metal pyramid roof, chimney).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 39.4, 0.6 m, margin 6.8, but 221.6 m2 trace is oversize for square pyramid plan (extensions/deck merged; candidate 1 named 'John Diem House' claimed in SU-1, rejected); documented house modelled within trace.
Chosen footprint: GERS 6ba93dae-9e74-4ddb-b434-674c3b792430 (Overture 2026-12-16.0, version
2), area 221.6 m2, candidate score 39.4, distance 0.6 m.
Anchor is the footprint ring vertex-mean (-111.49633216, 40.64272321),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.0 m, total
7.75 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
porch and extension roofs rebuilt as single continuous planes (one shed plane over the porch with pediment projection over the entrance bay, jigsaw-frieze band and brackets; single shed planes over rear/side extensions) replacing the stepped fragmented panels; paired facade windows completed. Oversize 221.6 m2 trace cannot be shrunk — documented square pyramid house modelled within it; identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Wilcocks, Walter and Ann, House (84002378)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3, features 3, materials 4, footprint-fit 2 (mean 3.10)
Verdict: HELD
Largest discrepancy: 221.6 m2 trace oversize for square pyramid plan; porch/extension roofs fragment into stepped panels.
footprintProblem: too-big
Regression check: Pyramid silhouette full scale, porch open on piers, no floating; roof panel stepping is geometry, not just painter.
Justification: Truncated pyramid, white siding, metal roof and ornate porch location match; oversize trace keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: 221.6 m2 trace is oversize for the square pyramid plan and porch/extension roofs still fragment into stepped panels despite the single-plane rebuild.
footprintProblem: too-big
Regression check: Vs stage 3: pediment projection, frieze band, brackets and paired facade windows added, but roof stepping is geometry, not only painter; pyramid silhouette full scale, porch open on piers.
Justification: Truncated pyramid, white siding, metal roof and ornate porch location match, but oversize trace and identity-held status keep it HELD.
