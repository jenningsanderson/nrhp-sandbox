---
nrhp_ref: 84002372
name: Welch-Sherman House
state: utah
county: summit
city: Park City
address: 59 Prospect Ave.
gers_id: 3cc8787a-d3aa-4060-be15-1fe383a15930
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4931749
lat: 40.63858832
eave_height_m: 4.2
total_height_m: 7.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002372
anchor:
  lon: -111.4931749
  lat: 40.63858832
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bb719c2592df5bc081d657b2be514440a318c51792df5bc0eec6cc4fbb514440c3f5285c8fdf5bc05f3af768bb514440283163658fdf5bc05d1a1aaabd51444075a098068fdf5bc0b11875adbd51444028be350b8fdf5bc0da07b4cfbe514440bb719c2592df5bc081d657b2be514440
  bbox:
  - -111.4932951
  - 40.6385288
  - -111.4931046
  - 40.6386356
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
# Welch-Sherman House (84002372)

## Evidence
Larger T/L cottage c.1891, gable roofs, long rear extension, cross-wing and stem-wing both three rooms deep, two front doors (stem-wing door flanked by paired windows, second door into north side of cross-wing, both arch-topped panels), prominent Italianate bay window on facade (shared with 57 Prospect), porch (Section 7 + photo: dark siding, bay with hip roof, chimney).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 27.3 (<34), 12.7 m; 168.4 m2 fits larger T/L with long rear extension (candidate 1 claimed by Jenkins 84002315 in SU-2, rejected).
Chosen footprint: GERS 3cc8787a-d3aa-4060-be15-1fe383a15930 (Overture 2026-12-16.0, version
2), area 168.4 m2, candidate score 27.3, distance 12.7 m.
Anchor is the footprint ring vertex-mean (-111.49317490, 40.63858832),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.2 m, total
7.95 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
prominent Italianate facade bay rebuilt larger and deeper with hip cap, paired front windows, side lights, trim band and brackets; both front doors made legible with enlarged arch-panel doors, transom bands and steps; paired windows flanking the stem-wing door and denser porch rail. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Welch-Sherman House (84002372)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3, features 3, materials 3.5, footprint-fit 2.5 (mean 3.10)
Verdict: HELD
Largest discrepancy: Prominent Italianate facade bay window is not prominent; two front doors weakly legible.
footprintProblem: unsure-match
Regression check: Larger T/L with long rear extension full scale, porch open, rhythm regular, no floating.
Justification: T/L mass, bay, porch, chimney and dark siding present; score 27.3 keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Italianate facade bay is larger/deeper but still not prominent from the rendered azimuths; both front doors remain weakly legible under the porch.
footprintProblem: unsure-match
Regression check: Vs stage 3: bay hip cap/paired windows/side lights/brackets, enlarged arch-panel doors and denser rail added; T/L with long rear extension full scale, porch open.
Justification: T/L mass, bay, porch, chimney and dark siding present. Identity-held (score 27.3); cache does not prove identity, so HELD.
