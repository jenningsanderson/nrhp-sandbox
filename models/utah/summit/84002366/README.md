---
nrhp_ref: 84002366
name: Urie, Matthew, House
state: utah
county: summit
city: Park City
address: 157 Park Ave.
gers_id: c88552df-ea9a-4bbb-8b8f-d86c1be85dcf
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.49508937
lat: 40.64054315
eave_height_m: 3.9
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002366
anchor:
  lon: -111.49508937
  lat: 40.64054315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006b4194d4aedf5bc059a725b1ff5144405e17d929b1df5bc0a8a6c931fe514440e78a5242b0df5bc0eb45a3f1fa5144402a55a2ecaddf5bc09d46ff70fc5144406b4194d4aedf5bc059a725b1ff514440
  bbox:
  - -111.4951882
  - 40.6404707
  - -111.4949905
  - 40.6406156
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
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
# Urie, Matthew, House (84002366)

## Evidence
1-story frame L-plan house c.1885 built in two sections (rectangular cabin + cross-wing on south side), gable roofs of differing type/line, narrow north-wall extension with separate east entrance (wood/coal shed), window south of door, single window on cross-wing gable end and another on north side of cross-wing, 2-over-2 windows, hip roof spanning entire east side extending down north side to extension door, porch across east side extended down north side (Section 7 + photo: light siding, snow roof, shed at front).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 155.5 m2, margin 60.5; L-plan of two near-equal wings fits trace.
Chosen footprint: GERS c88552df-ea9a-4bbb-8b8f-d86c1be85dcf (Overture 2026-12-16.0, version
1), area 155.5 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49508937, 40.64054315),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.05 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.35 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Independent judge — Urie, Matthew, House (84002366)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 4, openings 3.5, features 3.5, materials 3.5, footprint-fit 4 (mean 3.70)
Verdict: PASS
Largest discrepancy: North extension/wood-shed and differing roof lines are simplified.
footprintProblem: none
Regression check: L-plan silhouette full scale, wraparound open porch, regular openings, no floating.
Justification: Point-in-footprint two-section L house, porch wrap and light siding match photo/Section 7.
