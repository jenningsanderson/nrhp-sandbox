---
nrhp_ref: 99000620
name: House at 463 Park Ave.
state: utah
county: summit
city: Park City
address: 463 Park Ave.
gers_id: 571d0c10-253a-47eb-b143-c3cadf3628d6
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.49658735
lat: 40.64258503
eave_height_m: 4.6
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000620.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000620.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000620
anchor:
  lon: -111.49658735
  lat: 40.64258503
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ac6aee8dc6df5bc07a2af1ca3f524440ff7cb669c7df5bc0b4acfbc7425244405891d101c9df5bc01473b5ba41524440044e5bc8c8df5bc0209738f2405244400a9865f4c8df5bc0c765dcd440524440165d28aac8df5bc0b6e67dd23f524440f85a86eec8df5bc0517d31a53f5244407032607fc8df5bc04b7e7a223e5244406b33a9fcc6df5bc009ff7d213f524440b2272614c7df5bc06e96dc723f524440ac6aee8dc6df5bc07a2af1ca3f524440
  bbox:
  - -111.4966435
  - 40.6425212
  - -111.4964938
  - 40.642663
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
# House at 463 Park Ave. (99000620)

## Evidence
Wood-frame cross-wing house c.1886, 1.5 stories, gabled roofs on each wing, concrete foundation over full basement, east-facing, covered front porch with gablet over front stairway entry on three 4x4 posts with scrollwork brackets, balustrade around porch/stairway, pair of double-hung windows on front gable end with additional window centred in gable, original lean-to behind house to west, c.1915 addition at southwest corner (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 38.3, 1.7 m, margin 9.3, 122.9 m2 fits cross-wing house (candidate 1 is Wilcocks 84002378 in this tranche, rejected).
Chosen footprint: GERS 571d0c10-253a-47eb-b143-c3cadf3628d6 (Overture 2026-12-16.0, version
2), area 122.9 m2, candidate score 38.3, distance 1.7 m.
Anchor is the footprint ring vertex-mean (-111.49658735, 40.64258503),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.6 m, total
8.35 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Independent judge — House at 463 Park Ave. (99000620)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint-fit 3.5 (mean 3.50)
Verdict: PASS
Largest discrepancy: Lean-to/SW addition walls are blank and scrollwork brackets/balustrade detail is thin.
footprintProblem: none
Regression check: Cross-wing silhouette full scale, covered porch with gablet open, front pair plus gable window rhythm, no floating.
Justification: Cross-wing form, porch, additions and light siding match photo/Section 7.
