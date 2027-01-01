---
nrhp_ref: 84002354
name: Richardson, Jacob F., House
state: utah
county: summit
city: Park City
address: 245 Park Ave.
gers_id: ba84e645-bdb4-477e-bb87-de4265ced753
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4954061
lat: 40.6409447
eave_height_m: 3.9
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002354
anchor:
  lon: -111.4954061
  lat: 40.6409447
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c837256ab3df5bc054c554fa095244403f688709b4df5bc03b63a93f0c524440cda66d0db6df5bc0124658f90a52444056760b6eb5df5bc02ba803b408524440c837256ab3df5bc054c554fa09524440
  bbox:
  - -111.4954866
  - 40.6408906
  - -111.4953256
  - 40.6409988
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Richardson, Jacob F., House (84002354)

## Evidence
1-story frame true pyramid house c.1888, hip roof, square plan, symmetrical facade door slightly off-centre between windows, hip-roof porch spanning facade with original piers/balustrade, 1-over-1 windows, rear extension lengthened then incorporated into 1.5-story gable-roof addition in matching drop siding (Section 7 + photo: weathered siding, rear addition).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 34.5 tied with candidate 1, a 336.8 m2 merged trace rejected by size; candidate 0 (93.4 m2, 5.5 m) fits square pyramid house + rear addition. Nomination address 205 Park vs NRHP 245 Park noted.
Chosen footprint: GERS ba84e645-bdb4-477e-bb87-de4265ced753 (Overture 2026-12-16.0, version
2), area 93.4 m2, candidate score 34.5, distance 5.5 m.
Anchor is the footprint ring vertex-mean (-111.49540610, 40.64094470),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.87 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.45 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
rear addition rebuilt as a 1.5-storey gable-roof volume seated against the pyramid block with a trim junction band and upper rear windows (no longer a blocky shed junction); facade paired-window rhythm completed with a second narrow sash beside each facade window; porch rail and brackets added. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Richardson, Jacob F., House (84002354)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3, features 3, materials 3.5, footprint-fit 2.5 (mean 3.10)
Verdict: HELD
Largest discrepancy: Rear 1.5-storey addition roof junction is blocky and facade paired-window rhythm is sparse in render.
footprintProblem: unsure-match
Regression check: Hip pyramid silhouette full scale, open facade porch on piers, no floating.
Justification: Square pyramid house, hip porch, weathered walls and rear addition present; tied candidate/address discrepancy keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Rear 1.5-storey addition junction still produces spiky roof shards at the pyramid block; facade paired-window rhythm remains sparse in render.
footprintProblem: unsure-match
Regression check: Vs stage 3: rear addition is now a gable volume with upper windows and porch rail/brackets added, but roof-junction shards are geometry, not only painter sort; porch open, no floating.
Justification: Square pyramid house, hip porch, weathered walls and rear addition present. Identity-held (tied candidate, address discrepancy); cache does not prove identity, so HELD.
