---
nrhp_ref: 84002420
name: Williams, Reese, House
state: utah
county: summit
city: Park City
address: 421 Park Ave.
gers_id: 50db2e61-6b22-48fc-a7a0-973a235d4395
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49657462
lat: 40.64314458
eave_height_m: 6.6
total_height_m: 9.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002420
anchor:
  lon: -111.49657462
  lat: 40.64314458
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000be068e15c6df5bc0dc227a635252444059f6c9f6c6df5bc0cede196d555244401c9029c4c8df5bc070383d39545244406a2d7189c8df5bc0be1d3c6e535244403aeeefc7c8df5bc0acb24a4453524440b1dcd26ac8df5bc0001302035252444034a4e59bc8df5bc053e34ae25152444082fc112bc8df5bc02465e65d5052444047fe0527c7df5bc07d4e8b0b515244409a2a734ec7df5bc018cb999251524440be068e15c6df5bc0dc227a6352524440
  bbox:
  - -111.4966297
  - 40.6430776
  - -111.4964651
  - 40.643232
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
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
# Williams, Reese, House (84002420)

## Evidence
Frame two-story box house (pyramid variant) 1898, truncated hip roof, dormers on east and south sides with fishscale shingles, large stone/frame root cellar at southwest corner, symmetrical facade door centred between two broad single-pane transom windows with two 1-over-1 windows centred above, hip-roof porch on lathe-turned columns spanning facade with small gable projecting from porch roof centre (Section 7 + photo: white siding).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 36.0, 4.0 m, margin only 2.5 over candidate 1; 140.1 m2 fits two-story box + root cellar.
Chosen footprint: GERS 50db2e61-6b22-48fc-a7a0-973a235d4395 (Overture 2026-12-16.0, version
2), area 140.1 m2, candidate score 36.0, distance 4.0 m.
Anchor is the footprint ring vertex-mean (-111.49657462, 40.64314458),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.6 m, total
9.95 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
large stone/frame root cellar built full scale at the southwest corner (stone base, frame upper, door, shed cap); fishscale-shingle dormer fronts panelled in roof material with re-cut windows and trim cheeks; transom bands over the broad facade windows. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Williams, Reese, House (84002420)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 4, openings 3.5, features 3.5, materials 4, footprint-fit 2.5 (mean 3.50)
Verdict: HELD
Largest discrepancy: Stone/frame root cellar and fishscale dormer shingles are not legible.
footprintProblem: unsure-match
Regression check: Two-storey box silhouette full scale, open porch with centre gablet, stacked rhythm regular, no floating.
Justification: Truncated hip, dormers, porch and white siding match; margin 2.5 keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 4/3.5/3.5/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Stone/frame root cellar reads as a dark corner block and fishscale dormer shingles are only panelled, not textured.
footprintProblem: unsure-match
Regression check: Vs stage 3: root cellar built full scale, dormer fronts panelled with re-cut windows/cheeks and transom bands added; two-storey box, open porch with centre gablet, stacked rhythm regular.
Justification: Truncated hip, dormers, porch and white siding match. Identity-held (margin 2.5); cache does not prove identity, so HELD.
