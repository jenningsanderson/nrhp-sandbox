---
nrhp_ref: 84002246
name: Cavanaugh, James House
state: utah
county: summit
city: Park City
address: 564 Woodside Ave.
gers_id: 2044a66b-9c50-4030-b74f-c85385a3334b
overture_version: 1
status: held
held_reason: held pending review
identity_held: false
lon: -111.4978185
lat: 40.6448259
eave_height_m: 3.8
total_height_m: 7.1499999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002246
anchor:
  lon: -111.4978185
  lat: 40.6448259
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005b28999cdadf5bc0f4fbfecd8b5244404de19c6cdedf5bc01f6d776a89524440a643a7e7dddf5bc02c21698187524440b48aa317dadf5bc001b0f0e4895244405b28999cdadf5bc0f4fbfecd8b524440
  bbox:
  - -111.4979507
  - 40.6447603
  - -111.4976863
  - 40.6448915
publishable: false
footprint_problem: none
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: a0615442-0b4f-49cc-9e2f-183399232360
  judge_agent: d2d0839a-4f2b-4b65-8110-885de3de2824
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Cavanaugh, James House (84002246)

## Evidence
1-story frame pyramid house c.1891, truncated pyramid (hip) roof, square plan, door slightly off-centre between two horizontal 3-light window bands, small gable hood over door, side windows infilled with drop siding (Section 7 + photo: standing-seam metal roof, chimney at apex).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 36.8, 3.2 m, margin 7.9, 148.2 m2 square plan fits pyramid house + porch/hood.
Chosen footprint: GERS 2044a66b-9c50-4030-b74f-c85385a3334b (Overture 2026-12-16.0, version
1), area 148.2 m2, candidate score 36.8, distance 3.2 m.
Anchor is the footprint ring vertex-mean (-111.49781850, 40.64482590),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.91 to fit trace).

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

# Judge — Cavanaugh, James House (84002246)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 4/3/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Side elevations carry large glazed openings where Section 7 notes windows infilled with drop siding; facade 3-light bands read as tall single panes
footprintProblem: none
Regression check: Square pyramid silhouette full scale, truncated hip + apex chimney; facade bay rhythm (door between bands, gable hood) regular; no floating parts; no flat roof; no porch to enclose
Justification: Truncated pyramid, square plan, hood and metal-grey roof match photo/Section 7; 148.2 m2 trace fits square plan at scale 0.91.
