---
nrhp_ref: 84003997
name: Shields, John, House (Additional Documentation)
state: utah
county: summit
city: Park City
address: 416 Park Ave.
gers_id: a58620eb-f3f9-4d33-93cb-4bfbca2fafd9
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.49616092
lat: 40.6432208
eave_height_m: 4.0
total_height_m: 7.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003997
anchor:
  lon: -111.49616092
  lat: 40.6432208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000009b42a78c0df5bc04551fb08575244402bb2e77cc2df5bc0bcfd5eaf55524440a9328cbbc1df5bc01dca501553524440bcd463b6bfdf5bc0a51ded6e5452444009b42a78c0df5bc04551fb0857524440
  bbox:
  - -111.4962456
  - 40.6431605
  - -111.4960762
  - 40.6432811
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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
# Shields, John, House (Additional Documentation) (84003997)

## Evidence
1-story (two levels on steep hillside) frame true pyramid house 1901, hip roof, square plan, symmetrical facade door set between pairs of 1-over-1 windows, lathe-turned porch piers with simple brackets evenly spaced, low hip porch roof with small projecting pediment over entrance, drop/novelty siding, full-height lower level above grade at rear with two-story rear porch/balcony (1988), stone cellar room at southwest corner (Section 7 original + Additional Documentation + photos: grey siding after rehab).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 109.1 m2, margin 55.5; square pyramid plan fits trace. Additional Documentation (2022) with original 1984 form attached, via Utah SHPO (NARA/NPS copies unavailable).
Chosen footprint: GERS a58620eb-f3f9-4d33-93cb-4bfbca2fafd9 (Overture 2026-12-16.0, version
2), area 109.1 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49616092, 40.64322080),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.88 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.0 m, total
7.85 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Independent judge — Shields, John, House (Additional Documentation) (84003997)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3, features 3.5, materials 3.5, footprint-fit 4 (mean 3.50)
Verdict: PASS
Largest discrepancy: Lower hillside level is blank and rear two-storey porch/balcony supports are thin.
footprintProblem: none
Regression check: Pyramid silhouette full scale, facade porch open, paired rhythm, balcony grounded by posts, no floating.
Justification: Point-in-footprint square pyramid house, grey siding, pedimented porch and lower level match Additional Documentation/photos.
