---
nrhp_ref: 84002357
name: Streeter, Eugene, House
state: utah
county: summit
city: Park City
address: 335 Ontario Ave.
gers_id: 2557e938-797c-4e44-a099-40efeaa28ee0
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.49334039
lat: 40.64297138
eave_height_m: 3.8
total_height_m: 7.1499999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002357
anchor:
  lon: -111.49334039
  lat: 40.64297138
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000008b0236992df5bc0491927744d524440d987abb992df5bc001c34da14e5244403157ab1b94df5bc0d82f33c74d524440cca843b893df5bc04aa995534c52444014419c8793df5bc0a3daf1704c5244403e36131d93df5bc0e6a1a5e14a52444092239d8191df5bc07aa3fbde4b524440c76471ff91df5bc00eb9beb44d52444008b0236992df5bc0491927744d524440
  bbox:
  - -111.4934148
  - 40.6429102
  - -111.493256
  - 40.6430246
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Streeter, Eugene, House (84002357)

## Evidence
1-story frame T/L cottage c.1885, gable roofs, single-wall construction, porch spanning west side of stem-wing with lower half enclosed with boards instead of balustrade, two windows on cross-wing gable end, door+window on stem-wing, rear shed extension added by 1889 (Section 7 + photo: weathered siding, deteriorated in 1983).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 93.8 m2, margin 51.4; T/L + rear shed fits trace.
Chosen footprint: GERS 2557e938-797c-4e44-a099-40efeaa28ee0 (Overture 2026-12-16.0, version
1), area 93.8 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49334039, 40.64297138),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
7.1499999999999995 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Independent judge — Streeter, Eugene, House (84002357)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint-fit 4 (mean 3.60)
Verdict: PASS
Largest discrepancy: Rear shed/roof intersections are messy and unseen-elevation openings are inferred.
footprintProblem: none
Regression check: Open stem-wing porch with boarded lower half, regular cross-wing windows, no floating, full-scale T/L silhouette.
Justification: Point-in-footprint T/L cottage with porch, rear shed and weathered siding matches photo/Section 7.
