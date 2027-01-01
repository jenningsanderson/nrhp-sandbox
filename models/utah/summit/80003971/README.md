---
nrhp_ref: 80003971
name: St. Luke's Episcopal Church
state: utah
county: summit
city: Park City
address: 523 Park Ave.
gers_id: fee30d3f-2fb7-4302-b5f6-190fc5328ecd
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.4972174
lat: 40.6442865
eave_height_m: 4.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003971.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003971.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003971
anchor:
  lon: -111.4972174
  lat: 40.6442865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c367469ad3df5bc0ca9871097652444077bf65a9d0df5bc09f6fb0dc7752444083989537d1df5bc0512855ec79524440cf407628d4df5bc07b51161978524440c367469ad3df5bc0ca98710976524440
  bbox:
  - -111.4973241
  - 40.6442272
  - -111.4971107
  - 40.6443458
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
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
# St. Luke's Episcopal Church (80003971)

## Evidence
Small frame Gothic chapel, stone foundation, high-pitched tin roof with gable end to street, horizontal shiplap, east vestibule with paired doors and two pointed-arch windows above, 3 pointed-arch windows each side, west cathedral-glass window, rear storeroom (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: named Saint Lukes Episcopal Church, score 113.1, point-in-footprint.
Chosen footprint: GERS fee30d3f-2fb7-4302-b5f6-190fc5328ecd (Overture 2026-12-16.0, version
1), area 123.0 m2, candidate score 113.1, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49721740, 40.64428650),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.2 m, total
7.8 m, scaled from documented storey heights/photo proportions.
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
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for St. Luke's Episcopal Church (80003971). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 4/3.5/3/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: Roof plane is plain grey and oversized relative to shiplap walls; east vestibule paired doors/pointed windows are small.
footprintProblem: none
Regression check: Three pointed-arch windows per side regular; steep gable to street; cross finial present; no floating parts.
Justification: Small frame Gothic chapel, stone base, steep tin roof, vestibule and lancet rhythm match photo/Section 7; named point-in footprint.
