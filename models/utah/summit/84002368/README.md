---
nrhp_ref: 84002368
name: Walker, Samuel D., House
state: utah
county: summit
city: Park City
address: 1119 Park Ave.
gers_id: 6441b023-9ff9-4fdc-aafe-d7ca1887607a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.50187154
lat: 40.65027844
eave_height_m: 6.4
total_height_m: 9.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002368
anchor:
  lon: -111.50187154
  lat: 40.65027844
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a0000000d84094820e05bc0feb220393e534440a8a1574d21e05bc0ed33c2363d53444096c338c920e05bc08e8de5023c5344403171f5ad20e05bc02980bd1d3c534440dd44888620e05bc07cac2a453c53444019d3026a20e05bc0f9cd0e023c5344406cff6f9120e05bc03b6178db3b53444037d5a42520e05bc0659ea6e03a534440148c94771fe05bc094089e8c3b5344402cff10d11ee05bc08f09e7093a5344403e84a7461ee05bc0be45cc913a53444085d448a61ee05bc0d09618703b534440b5b7a51f1ee05bc0419479f53b534440d3eaf5381de05bc02aa09adc395344403f7672e11be05bc0a0b657303b534440c2267c001ce05bc0a0127c783b534440103a8d591be05bc02980bd1d3c534440fd27243e1ce05bc057b66a323e534440af2880bd1de05bc08e7340b73c534440442d72f41de05bc081f398373d53444092b3b0a71de05bc0690def833d534440bb8e82f11de05bc09977e62f3e5344403868af3e1ee05bc0461d67e43d53444008292e7d1ee05bc0da9486753e53444013ffc1d11fe05bc0b77c24253d5344400d84094820e05bc0feb220393e534440
  bbox:
  - -111.5020326
  - 40.6502033
  - -111.5016693
  - 40.6503436
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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
# Walker, Samuel D., House (84002368)

## Evidence
Two-story frame hall-and-parlor house c.1895, second story added c.1905 to one-story house (siding groove change at juncture), gable roof, door slightly off-centre between two first-floor windows, porch on lathe-turned piers spanning facade, identical 1-over-1 windows both stories, one-car garage added to north side, shutters added to facade (Section 7 + photo: light siding, cinder-block garage in front).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 explicitly rejected: point-in footprint named 'Peter Clark House' is claimed by Clark 84002247 in SU-2 (1135 Park). Reassigned to candidate 1 (252.9 m2 merged trace, 3.5 m, score 36.5) south of the Clark trace by nearest/address-order convergence; identity held, trace oversize (house+garage+additions merged), documented house modelled within it.
Chosen footprint: GERS 6441b023-9ff9-4fdc-aafe-d7ca1887607a (Overture 2026-12-16.0, version
1), area 252.9 m2, candidate score 36.5, distance 3.5 m.
Anchor is the footprint ring vertex-mean (-111.50187154, 40.65027844),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.4 m, total
9.45 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
garage rebuilt at documented one-car scale within the merged trace: siding face with a single correctly sized panelled garage door and a gable roof replacing the flat block with oversize opening; facade shutters and the second-storey siding-groove band added. Merged 252.9 m2 trace cannot be shrunk — documented house+garage modelled within it; identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Walker, Samuel D., House (84002368)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3.5, features 3, materials 3.5, footprint-fit 2 (mean 3.10)
Verdict: HELD
Largest discrepancy: 252.9 m2 merged trace (house+garage/additions) is far oversize; garage reads as flat-roof block with oversize opening.
footprintProblem: merged
Regression check: Two-storey silhouette and open facade porch full scale, stacked window rhythm regular, no floating.
Justification: House form/porch/light siding match, but reassignment to merged trace keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: 252.9 m2 merged trace (house+garage+additions) remains far oversize for the documented house, even with the garage rebuilt at one-car scale.
footprintProblem: merged
Regression check: Vs stage 3: flat garage block/oversize opening replaced by gabled one-car garage with panelled door, shutters and siding-groove band added; porch open, stacked rhythm regular.
Justification: House form, porch and light siding match, but merged footprint and identity-held reassignment keep it HELD.
