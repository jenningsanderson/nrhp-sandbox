---
nrhp_ref: 84002338
name: Morgan, Jesse, House
state: utah
county: summit
city: Park City
address: 1027 Woodside Ave.
gers_id: 4bde5d69-e123-464d-8077-a5a334ad4594
overture_version: 2
status: held
held_reason: held pending review
identity_held: false
lon: -111.50159795
lat: 40.64915828
eave_height_m: 3.8
total_height_m: 7.1499999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002338
anchor:
  lon: -111.50159795
  lat: 40.64915828
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f2de628f1ae05bc01f2b9db4155344405ef7b1dd18e05bc0f401dc8717534440db9f30cd19e05bc09a829087195344406f87e17e1be05bc0596b28b517534440f2de628f1ae05bc01f2b9db415534440
  bbox:
  - -111.5016782
  - 40.6490999
  - -111.5015177
  - 40.6492166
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
# Morgan, Jesse, House (84002338)

## Evidence
1-story frame T/L cottage c.1889, gable roofs, porch spanning east side of stem-wing with slender square piers/straight-post balustrade, paired 1-over-1 windows in cross-wing gable end, door+window on stem-wing, second door south cross-wing partly enclosed/replaced by window, shed-roof rear extension in narrow lap siding vs drop-siding main section (Section 7 + photo: dark siding, raised porch).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 38.2, 1.8 m, margin 5.6, 88.6 m2 fits T/L + rear shed extension.
Chosen footprint: GERS 4bde5d69-e123-464d-8077-a5a334ad4594 (Overture 2026-12-16.0, version
2), area 88.6 m2, candidate score 38.2, distance 1.8 m.
Anchor is the footprint ring vertex-mean (-111.50159795, 40.64915828),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.92 to fit trace).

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

# Judge — Morgan, Jesse, House (84002338)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Rear shed siding contrast (narrow lap vs drop) not legible; second south door/window change simplified
footprintProblem: none
Regression check: T/L silhouette full scale; paired cross-wing windows + stem door/window rhythm regular; east porch open on slender piers with balustrade; nothing floating; no flat roof
Justification: 88.6 m2 trace fits T/L + rear shed; dark siding and raised porch match photo p.1/Section 7.
