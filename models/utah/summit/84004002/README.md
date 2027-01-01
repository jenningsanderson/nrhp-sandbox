---
nrhp_ref: 84004002
name: Weeter, John C., House
state: utah
county: summit
city: Park City
address: 483 Norfolk
gers_id: 60c15018-d4dc-46d7-b4f5-2ca89f4c3692
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.50080908
lat: 40.64739465
eave_height_m: 4.4
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84004002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84004002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84004002
anchor:
  lon: -111.50080908
  lat: 40.64739465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002497a4d70be05bc0dcfa44f9dd5244406b8885b50ce05bc005d0decfdf524440e16d94ab0ee05bc01d609caedd524440cf1c48cd0de05bc0f58a02d8db5244402497a4d70be05bc0dcfa44f9dd524440
  bbox:
  - -111.5008954
  - 40.6473341
  - -111.5007228
  - 40.6474552
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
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
# Weeter, John C., House (84004002)

## Evidence
1.5-story pyramid-house variant 1895, most elaborate example: long rectangular form deep on lot, truncated gable roof with clipped gable on facade, fishscale shingles in gable section, gable projecting from clipped roof over paired gable windows, decorative pediment with sunburst on porch over entrance bay, pent corners on facade with windows and lacey brackets, lathe-turned porch piers, spindle band, symmetrical facade door slightly off-centre between two windows, low-pitch hip porch spanning facade (Section 7 + photo: white siding, picket fence).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 36.2, 3.8 m, margin only 3.6; 94.8 m2 fits clipped-gable variant. Nomination address 843 Norfolk vs NRHP 483 Norfolk (843 fits street numbering sequence).
Chosen footprint: GERS 60c15018-d4dc-46d7-b4f5-2ca89f4c3692 (Overture 2026-12-16.0, version
2), area 94.8 m2, candidate score 36.2, distance 3.8 m.
Anchor is the footprint ring vertex-mean (-111.50080908, 40.64739465),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.91 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.4 m, total
8.35 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
elaborate signature ornament built: sunburst pediment (round window with radial trim) over the entrance bay, pent corners with windows at both facade corners, dense spindle band under the porch roof, fishscale gable panel with paired windows under a projecting gable, and porch brackets. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Weeter, John C., House (84004002)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3.5, features 3, materials 4, footprint-fit 2.5 (mean 3.30)
Verdict: HELD
Largest discrepancy: Elaborate sunburst pediment, pent corners, spindle band and fishscale gable are largely absent.
footprintProblem: unsure-match
Regression check: Clipped-gable silhouette full scale, open hip porch, regular tall windows, no floating.
Justification: Long clipped-gable variant, white siding and porch match; margin 3.6/address discrepancy keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Signature sunburst pediment, pent corners and spindle band are built but compressed at the facade end and barely legible at azimuths 0/180.
footprintProblem: unsure-match
Regression check: Vs stage 3: sunburst/round window, pent-corner windows, spindle band, fishscale gable and brackets added; clipped-gable silhouette full scale, open hip porch, regular tall windows.
Justification: Long clipped-gable variant, white siding and porch match. Identity-held (margin 3.6, address discrepancy); cache does not prove identity, so HELD.
