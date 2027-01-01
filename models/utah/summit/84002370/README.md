---
nrhp_ref: 84002370
name: Watson, Irinda, House
state: utah
county: summit
city: Park City
address: 610 Park Ave.
gers_id: 29c5e193-f7a7-498f-92b5-7b2d3d324897
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4976083
lat: 40.64582315
eave_height_m: 4.4
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002370
anchor:
  lon: -111.4976083
  lat: 40.64582315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000031c390e6d9df5bc0df9e8c96a85244407a36ab3ed7df5bc0c1519731aa524440c7b94db8d7df5bc0a260c614ac52444067046564dadf5bc0972e0e78aa52444031c390e6d9df5bc0df9e8c96a8524440
  bbox:
  - -111.4977046
  - 40.6457699
  - -111.4975125
  - 40.6458765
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
# Watson, Irinda, House (84002370)

## Evidence
1.5-story pyramid-house variant c.1905, long rectangular form deep on lot, truncated gable roof with clipped gable on facade, pair of second-story windows centred in gable section over door, symmetrical facade door slightly off-centre between windows, low-pitch hip porch spanning facade on lathe-turned columns with lacey brackets, large dormers on north+south sides at east (rear) end, 1-over-1 windows (Section 7 + photo: white siding, dark trim).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidates 0-2 explicitly rejected: candidate 0 named 'John F. Cunningham House' claimed by 84002249 in SU-2 (606 Park); candidates 1-2 are 286/460 m2 merged blocks rejected by size. Reassigned to candidate 3 (100.8 m2, 5.7 m, score 34.3) north-west of the Cunningham trace by address-order/size convergence; identity held (near-duplicate candidate 4, margin 1.7).
Chosen footprint: GERS 29c5e193-f7a7-498f-92b5-7b2d3d324897 (Overture 2026-12-16.0, version
2), area 100.8 m2, candidate score 34.3, distance 5.7 m.
Anchor is the footprint ring vertex-mean (-111.49760830, 40.64582315),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.95 to fit trace).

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
large rear side dormers rebuilt full scale on both slopes (wide walls, gable roofs, large windows, trim cheeks) replacing the small roof gablets; lacey porch brackets added under the hip porch. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Watson, Irinda, House (84002370)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3.5, features 3, materials 4, footprint-fit 2.5 (mean 3.30)
Verdict: HELD
Largest discrepancy: Documented large rear side dormers are reduced to small roof gablets.
footprintProblem: unsure-match
Regression check: Clipped-gable facade and open hip porch full scale, tall-window rhythm regular, no floating.
Justification: Long pyramid-variant, white siding, porch and paired gable windows match; near-duplicate candidate keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Large rear side dormers are now full scale but their roof junctions throw triangular shards into the main roof planes.
footprintProblem: unsure-match
Regression check: Vs stage 3: small gablets replaced by wide dormers with large windows/trim cheeks and porch brackets added; clipped-gable facade and open hip porch full scale, no floating.
Justification: Long pyramid-variant, white siding, porch and paired gable windows match. Identity-held (near-duplicate candidate, margin 1.7); cache does not prove identity, so HELD.
