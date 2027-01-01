---
nrhp_ref: 84002270
name: Frkovich, Mike, House
state: utah
county: summit
city: Park City
address: 162 Daly Ave.
gers_id: 79ed7e68-a828-4568-9f16-f5adde7a3ac8
overture_version: 1
status: held
held_reason: held pending review
identity_held: false
lon: -111.49563865
lat: 40.63760401
eave_height_m: 3.8
total_height_m: 7.1499999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002270.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002270.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002270
anchor:
  lon: -111.49563865
  lat: 40.63760401
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006c674e4db8df5bc010f80d5d9a514440c0f51730b7df5bc0d3b947db9d51444084a91c49b8df5bc01a941fa79e514440c598aa6ab8df5bc04489963c9e514440722486d3b8df5bc0c162c3899e51444077e1bd59b9df5bc0a4f32be79c514440d12cbfc2b8df5bc00faa1e7a9c51444036f22f38b9df5bc0d421dc099b5144406c674e4db8df5bc010f80d5d9a514440
  bbox:
  - -111.4956879
  - 40.6375233
  - -111.4955559
  - 40.6376542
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
# Frkovich, Mike, House (84002270)

## Evidence
1-story frame T/L cottage c.1895 by addition, gable roofs, stem-wing door centred between two windows, two double-hung windows in cross-wing gable end, narrow door in north side of cross-wing, rear shed extension (Section 7 + photo: two chimneys).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 90.9 m2, margin 53.2; T/L + rear shed fits trace.
Chosen footprint: GERS 79ed7e68-a828-4568-9f16-f5adde7a3ac8 (Overture 2026-12-16.0, version
1), area 90.9 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49563865, 40.63760401),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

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

# Judge — Frkovich, Mike, House (84002270)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Fine ornament (pediment heads) minimal and rear shed plain
footprintProblem: none
Regression check: T/L silhouette full scale with two chimneys as photo; stem door-between-windows and cross-wing pair rhythm regular; porch open on piers; nothing floating; no flat roof
Justification: Point-in-footprint 90.9 m2, margin 53.2; massing, openings and features match Section 7/photo p.1.
