---
nrhp_ref: 83003192
name: Lyons, Oscar F., House
state: utah
county: summit
city: Peoa
address: Woodenshoe Rd.
gers_id: 60150a30-71e3-4428-b4af-0e1b3171328d
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.34017714
lat: 40.72357796
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003192
anchor:
  lon: -111.34017714
  lat: 40.72357796
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b8a2de9dc6d55bc0c575e7e4a05c4440f48f1903c6d55bc06d927aaa9e5c4440599aa5aec6d55bc0d9486d3d9e5c4440e283e85ac5d55bc064b4e963995c444036cd9607c4d55bc0280cca349a5c4440dd67f052c5d55bc0c1ecf9f59e5c4440a1aeff84c4d55bc0f62dce739f5c4440009d9328c5d55bc08f00c9cfa15c4440b8a2de9dc6d55bc0c575e7e4a05c4440
  bbox:
  - -111.3402516
  - 40.7234311
  - -111.3400897
  - 40.7236881
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Lyons, Oscar F., House (83003192)

## Evidence
2-story plank-on-plank I-house, shiplap siding, gabled roof, brick gable-end chimneys, symmetrical 3-bay west facade, Gothic pointed-arch wall dormers over upper windows, central gabled portico on turned posts, projecting ground-floor bay windows (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint. Elongated trace includes rear depth; I-house modelled within it.
Chosen footprint: GERS 60150a30-71e3-4428-b4af-0e1b3171328d (Overture 2026-12-16.0, version
5), area 199.1 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.34017714, 40.72357796),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.2 m, total
9.2 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Gothic wall dormers and ground-floor bays enlarged full-scale, central portico widened, rear volume abutted to end roof-plane overlap, brick chimneys to scale.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Lyons, Oscar F., House (83003192). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3/3/2.5/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Gothic pointed-arch wall dormers and projecting ground-floor bay windows do not read; central portico is small and roof planes fragment.
footprintProblem: none
Regression check: 3-bay facade regular in one azimuth; brick chimneys thin/tall; no floating geometry.
Justification: I-house shiplap massing is present within elongated trace, but signature dormers/bays/portico are under-scaled.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.42, 0.32, 0.24), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Gothic pointed-arch wall dormers and central portico still fragment at az140; brown roof dominates white shiplap.
footprintProblem: none
Regression check: Stage 5 vs 3: wall dormers/ground bays enlarged, portico widened, rear volume abutted, chimneys to scale; window rhythm regular, no regression.
Justification: I-house massing, symmetrical bays, bay windows and brick chimneys read, below pass mean on features/materials.
