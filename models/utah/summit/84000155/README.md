---
nrhp_ref: 84000155
name: Diem, John, House
state: utah
county: summit
city: Park City
address: 401 Park Ave.
gers_id: 1bce12bb-d6c0-4784-9846-55d5a3875a5e
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.4963987
lat: 40.64287095
eave_height_m: 4.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000155
anchor:
  lon: -111.4963987
  lat: 40.64287095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000dc4b299c3df5bc03a306fc449524440a857ca32c4df5bc0f72004e44b524440acaf09c4c6df5bc09ef5df394a5244407d451218c6df5bc0c96658d64752444072416c9fc4df5bc08dec4acb4852444007184cb2c4df5bc010cb660e495244400dc4b299c3df5bc03a306fc449524440
  bbox:
  - -111.4965067
  - 40.6428173
  - -111.4963135
  - 40.642941
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Diem, John, House (84000155)

## Evidence
1.5-story pyramid house 25x37 ft, truncated hip roof, dormers east/west/south (east with jigsaw ornament), symmetrical facade, low hip-roof porch spanning facade with enclosed pier spaces, second south door with shed porch (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: named John Diem House, score 106.7, point-in-footprint.
Chosen footprint: GERS 1bce12bb-d6c0-4784-9846-55d5a3875a5e (Overture 2026-12-16.0, version
2), area 120.1 m2, candidate score 106.7, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49639870, 40.64287095),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.4 m, total
8.2 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Diem, John, House (84000155). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3.5/3.5/3.5/3/4.5 = 3.60
Verdict: PASS
Largest discrepancy: Walls and roof are both flat brown, losing siding/shingle contrast; enclosed pier spaces of facade porch are weak.
footprintProblem: none
Regression check: Truncated hip/pyramid roof correct; dormers present full scale; porch open on posts; windows regular; no floating parts.
Justification: Pyramid house form, dormers, symmetrical facade and hip porch match photo/Section 7; named point-in footprint.
