---
nrhp_ref: 99000217
name: St. John's Swedish Lutheran Church
state: utah
county: summit
city: Park City
address: 323 Park Ave.
gers_id: 7e343767-bf6b-4a51-9f04-167bb700e848
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.495608
lat: 40.64138252
eave_height_m: 4.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000217
anchor:
  lon: -111.495608
  lat: 40.64138252
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f654a90b6df5bc03533e9a5185244407f068a0eb7df5bc046c6b4801a524440e96bf184b9df5bc06a46abff18524440e9cab106b9df5bc0c5f30824175244407f654a90b6df5bc03533e9a518524440
  bbox:
  - -111.4956982
  - 40.6413312
  - -111.4955178
  - 40.6414338
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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
# St. John's Swedish Lutheran Church (99000217)

## Evidence
One-story wood-frame drop-siding church 1907, standing-seam metal gable roof, concrete foundation, small entry vestibule ~8.5x5 ft with gable roof, double doors, stained-glass transom and wood pediment, cornice returns on both gables, cross at gable tip (historic photo), three pointed-arch windows on each of north+south elevations, rear addition with stepped-down roofline, back door flanked by windows on south, two 2-over-2 windows + small gable window on rear (Section 7 + photo/plan).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 92.4 m2, margin 58.6; church + vestibule + rear addition fits trace.
Chosen footprint: GERS 7e343767-bf6b-4a51-9f04-167bb700e848 (Overture 2026-12-16.0, version
2), area 92.4 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49560800, 40.64138252),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.95 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.8 m, total
9.0 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Independent judge — St. John's Swedish Lutheran Church (99000217)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 4, openings 4, features 4, materials 3.5, footprint-fit 4 (mean 3.90)
Verdict: PASS
Largest discrepancy: Stained-glass transom, cornice returns and rear opening detail are simplified.
footprintProblem: none
Regression check: Gable church silhouette full scale with cross, vestibule grounded, three pointed-arch windows per side in regular rhythm, no floating.
Justification: Point-in-footprint drop-siding church, metal roof, vestibule, rear addition and cross match.
