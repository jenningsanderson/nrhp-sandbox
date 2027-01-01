---
nrhp_ref: 96001324
name: Park City High School Mechanical Arts Building
state: utah
county: summit
city: Park City
address: 1167 Woodside
gers_id: 689290c2-f7f3-42d3-b928-af0498f3862a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.50285065
lat: 40.65040465
eave_height_m: 6.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001324
anchor:
  lon: -111.50285065
  lat: 40.65040465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000d2ec2b92be05bc09d1441f740534440ddd1ff722de05bc0a1c5089744534440cf143aaf31e05bc0f7d50bf43f534440ff70fcf52fe05bc0f32444543c5344400d2ec2b92be05bc09d1441f740534440
  bbox:
  - -111.5030325
  - 40.6502786
  - -111.5026688
  - 40.6505307
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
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
# Park City High School Mechanical Arts Building (96001324)

## Evidence
One-story brick mechanical arts building 1935-36 next to Park City High School, low-pitched gabled roof with surrounding parapet wall, walls broken into vertical panels by low-relief pilasters with stylized geometric concrete capitals projecting through coping (crenelated), front (east) facade three bays each divided into three sections by narrower pilasters, garage door in north end of front elevation, north+south elevations four bays, steel sash multi-light hopper windows throughout, rectangular plan ~4500 sq ft, 20 ft ceiling peak (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 explicitly rejected: 1551.4 m2 trace is the Park City High School footprint claimed by 15000959 in SU-1. Reassigned to candidate 1 (405.9 m2, 18.3 m) by size convergence with documented ~4500 sq ft (418 m2); identity held (reassignment, score 21.7).
Chosen footprint: GERS 689290c2-f7f3-42d3-b928-af0498f3862a (Overture 2026-12-16.0, version
2), area 405.9 m2, candidate score 21.7, distance 18.3 m.
Anchor is the footprint ring vertex-mean (-111.50285065, 40.65040465),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.91 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.2 m, total
7.4 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain brick texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
parapet and crenelated pilaster capitals rebuilt full scale (raised capitals with finials projecting through the coping on both long elevations, continuous coping band); low gable lowered behind the parapet so the roof no longer reads as a large gable slab; front garage door enlarged with panel lines and header; steel-sash mullions added. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Park City High School Mechanical Arts Building (96001324)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 4, openings 4, features 3.5, materials 3.5, footprint-fit 2.5 (mean 3.50)
Verdict: HELD
Largest discrepancy: Parapet/crenelated pilaster capitals and front garage door are simplified; roof reads as large gable slab.
footprintProblem: unsure-match
Regression check: Long rectangular silhouette full scale, pilaster/window rhythm regular, flat-ish roof planes clean, no floating.
Justification: Brick mechanical-arts block, pilasters and steel-sash rhythm match; reassignment from high-school trace keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 4/4/3.5/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Parapet/crenelated pilaster capitals are now full scale but the dark roof still reads as a large slab behind the parapet; front garage door is not visible at these azimuths.
footprintProblem: unsure-match
Regression check: Vs stage 3: raised capitals with finials, continuous coping, lowered gable, enlarged panelled garage door and steel-sash mullions added; long rectangular silhouette, pilaster/window rhythm regular, no floating.
Justification: Brick mechanical-arts block, pilasters and steel-sash rhythm match. Identity-held (reassignment from high-school trace, score 21.7); cache does not prove identity, so HELD.
