---
nrhp_ref: 88003000
name: Echo Church and School
state: utah
county: summit
city: Echo
address: Temple Ln.
gers_id: 8dc4cca1-285d-4a46-9049-852f8c6e6920
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.44135625
lat: 40.97844415
eave_height_m: 4.6
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003000.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003000.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003000
anchor:
  lon: -111.44135625
  lat: 40.97844415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009f93de373edc5bc06891ed7c3f7d44400ffe34a440dc5bc03398d06e3e7d4440b03db32440dc5bc0ffa4ebd33b7d444040d35cb83ddc5bc0349e08e23c7d44409f93de373edc5bc06891ed7c3f7d4440
  bbox:
  - -111.4414454
  - 40.9783883
  - -111.4412671
  - 40.9785
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Echo Church and School (88003000)

## Evidence
One-story brick Late Gothic Revival church/school 1876, stretcher-bond Echo brick on sandstone foundation, rectangular symmetrical massing, gabled roof and front porch facing west, steeply pitched porch gable with central pendant, square clapboard belfry with flared base and squat pyramidal roof (originally Gothic spire), wide cornice, stone keystone lintels, clipped gables, rear chimney/flue offsetting belfry, main room 50x25 ft (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted by exact name convergence: named 'Echo Church', 118.3 m2 vs documented 50x25 ft (116 m2) main room, despite 27.4 m distance (score 29.3); all other candidates >=61 m and unnamed. Identity not held (name + dimensions).
Chosen footprint: GERS 8dc4cca1-285d-4a46-9049-852f8c6e6920 (Overture 2026-12-16.0, version
2), area 118.3 m2, candidate score 29.3, distance 27.4 m.
Anchor is the footprint ring vertex-mean (-111.44135625, 40.97844415),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.6 m, total
11.5 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain brick texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Independent judge — Echo Church and School (88003000)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 4, openings 4, features 4, materials 3.5, footprint-fit 4.5 (mean 4.00)
Verdict: PASS
Largest discrepancy: Belfry is brick-red instead of square clapboard and clipped gables/keystones are simplified.
footprintProblem: none
Regression check: Church silhouette full scale, west porch open, arched side rhythm regular, belfry grounded, no floating.
Justification: Exact-name/dimension match (118.3 vs 116 m2), brick rectangular church, belfry, porch and rear chimney match.
