---
nrhp_ref: 84002299
name: House at 555 Deer Valley Road
state: utah
county: summit
city: Park City
address: 555 Deer Valley Rd.
gers_id: e5e6dda4-04b4-4feb-a747-509d6f2144cf
overture_version: 2
status: held
held_reason: held pending review
identity_held: false
lon: -111.4908813
lat: 40.6455284
eave_height_m: 3.8
total_height_m: 7.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002299
anchor:
  lon: -111.4908813
  lat: 40.6455284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000064c7eb666bdf5bc078befad3a1524440f99dcb796bdf5bc06dd4f9a69f5244408214e1cb69df5bc02be56b859f524440ee3d01b969df5bc036cf6cb2a152444064c7eb666bdf5bc078befad3a1524440
  bbox:
  - -111.4909348
  - 40.6454932
  - -111.4908278
  - 40.6455636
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
# House at 555 Deer Valley Road (84002299)

## Evidence
1-story frame pyramid house c.1895 with true pyramid roof (not truncated), square plan, symmetrical facade, hip-roof porch spanning facade width, second door west side with simple porch, rear shed extension north projecting past west side, 1-over-1 windows south+east (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 63.7 m2, margin 56.4; square pyramid + rear shed fits trace.
Chosen footprint: GERS e5e6dda4-04b4-4feb-a747-509d6f2144cf (Overture 2026-12-16.0, version
2), area 63.7 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49088130, 40.64552840),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
7.55 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Judge — House at 555 Deer Valley Road (84002299)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Porch roof panels fragment in painter render and chimney is not prominent in photo; fine trim minimal
footprintProblem: none
Regression check: True (untruncated) pyramid silhouette full scale as Section 7 stresses; symmetrical facade rhythm regular; hip porch open spanning facade, second west door porch present; nothing floating; no flat roof
Justification: Point-in 63.7 m2, margin 56.4; massing/openings/features match photo p.1.
