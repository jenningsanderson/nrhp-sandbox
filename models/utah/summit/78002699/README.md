---
nrhp_ref: 78002699
name: Washington School
state: utah
county: summit
city: Park City
address: 541 Park Ave.
gers_id: db41b7dd-6a71-4acf-b83b-a009a81ed3fc
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.49737733
lat: 40.64461425
eave_height_m: 7.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002699.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002699.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002699
anchor:
  lon: -111.49737733
  lat: 40.64461425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000223999b8d5df5bc05c21078085524440081c0934d8df5bc087a6ecf48352444045f5d6c0d6df5bc0e9da72897e52444064004d29d4df5bc05f4d542580524440edfa6074d4df5bc065c2d43b815244409445065ed2df5bc00b5d2e8782524440ac9b4132d3df5bc0f713df9a855244403f243262d5df5bc0da006c4084524440223999b8d5df5bc05c21078085524440
  bbox:
  - -111.497571
  - 40.6444866
  - -111.4972148
  - 40.6447023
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
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Washington School (78002699)

## Evidence
1889 T-plan limestone school, split-level 2 stories, T-gable wood-shingle roof, 3 brick chimneys, pediment dormers, circular windows in upper storey, paired panel doors, central square bell tower/cupola on columns with steep roof and flag pole (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: named Washington School House Hotel, score 49.8, 8.7 m, 412.3 m2.
Chosen footprint: GERS db41b7dd-6a71-4acf-b83b-a009a81ed3fc (Overture 2026-12-16.0, version
2), area 412.3 m2, candidate score 49.8, distance 8.7 m.
Anchor is the footprint ring vertex-mean (-111.49737733, 40.64461425),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 7.6 m, total
11.6 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain stone texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Washington School (78002699). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Side opening rhythm is sparse/irregular and bell-tower cap posts are very thin, though cupola, dormers, circular window and three chimneys are present.
footprintProblem: none
Regression check: T-gable silhouette full scale; tower/cupola and flagpole present; no floating geometry beyond thin posts; windows mostly regular.
Justification: Limestone T-plan school with steep roof, chimneys, dormers and central bell tower matches photo/Section 7 at the pass threshold.
