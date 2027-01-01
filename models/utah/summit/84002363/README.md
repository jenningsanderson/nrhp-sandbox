---
nrhp_ref: 84002363
name: Thomas, Milton and Minerva, House
state: utah
county: summit
city: Park City
address: 445 Park Ave.
gers_id: 78b2e77c-c4bb-4418-8c42-537a0248ce64
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49677655
lat: 40.6435061
eave_height_m: 4.3
total_height_m: 8.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002363
anchor:
  lon: -111.49677655
  lat: 40.6435061
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f2f6d676c9df5bc08f3287495d524440b032bf3fcadf5bc08192020b605244404b7e1f69cbdf5bc0a0f364485f524440cd172076cbdf5bc0055db1755f5244403efbdbafccdf5bc0ff4355a75e52444032c687d9cbdf5bc0a77a8db85b524440f2f6d676c9df5bc08f3287495d524440
  bbox:
  - -111.4968681
  - 40.6434241
  - -111.4966714
  - 40.643556
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Thomas, Milton and Minerva, House (84002363)

## Evidence
1.5-story frame hall-and-parlor house c.1880 on raised stone foundation, gable roof, atypical facade with two windows on one side of door and single window on other, front porch formed by roof-edge extension spanning facade on square columns with straight-post balustrade, monumental in-period gable dormer with drop siding, fishscale-shingle gable and shed-roof porch on square posts across dormer front (Section 7 + photo: light siding, metal roof, garage below grade front).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 33.2 (<34), 6.8 m, margin only 3.0; 140.3 m2 fits 1.5-story hall-and-parlor + monumental dormer.
Chosen footprint: GERS 78b2e77c-c4bb-4418-8c42-537a0248ce64 (Overture 2026-12-16.0, version
2), area 140.3 m2, candidate score 33.2, distance 6.8 m.
Anchor is the footprint ring vertex-mean (-111.49677655, 40.64350610),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.3 m, total
8.15 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
monumental dormer roof completed with fishscale-gable panel, round gable window and stepped barge trim; below-grade garage built as a stone retaining wall with garage door across the front below the porch, and the raised stone foundation banded around the block. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Thomas, Milton and Minerva, House (84002363)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 4, openings 3.5, features 4, materials 4, footprint-fit 2.5 (mean 3.60)
Verdict: HELD
Largest discrepancy: Monumental dormer roof is simplified; below-grade garage is absent.
footprintProblem: unsure-match
Regression check: Dormer and facade porch full scale and open, regular openings, metal roof flat planes clean, no floating.
Justification: Hall-and-parlor form, monumental dormer with its porch, light siding/metal roof match; score 33.2/margin 3.0 keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 4/3.5/4/4/2.5 = 3.60
Verdict: HELD
Largest discrepancy: Monumental dormer stepped barge/fishscale gable is simplified and the below-grade garage reads mainly as a dark band under the porch.
footprintProblem: unsure-match
Regression check: Vs stage 3: dormer gable panel/round window/stepped trim, stone foundation band and garage retaining wall added; dormer and facade porch full scale and open, metal roof planes clean.
Justification: Hall-and-parlor form, monumental dormer with porch, light siding and metal roof match. Identity-held (score 33.2, margin 3.0); cache does not prove identity, so HELD despite mean above 3.5.
