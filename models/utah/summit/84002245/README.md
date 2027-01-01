---
nrhp_ref: 84002245
name: Cassidy, James, House
state: utah
county: summit
city: Park City
address: 33 King Rd.
gers_id: ec527910-acac-4b45-844c-ffed603d54e8
overture_version: 2
status: held
held_reason: held pending review
identity_held: false
lon: -111.49497929
lat: 40.63936267
eave_height_m: 3.9
total_height_m: 7.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002245
anchor:
  lon: -111.49497929
  lat: 40.63936267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000efe3688eacdf5bc0400d2950d5514440e3c28190acdf5bc010898c58d5514440e9825550acdf5bc0270dda50d65144404e76d8e9acdf5bc0869f49acd6514440cb38fc24addf5bc0ebeef08dd751444013e85d06addf5bc0b56565a0d7514440bf2e1e39addf5bc06e855561d8514440787fbc57addf5bc0a30ee14ed8514440f52ad780addf5bc05b00bfebd8514440c51968e3addf5bc014de2fb0d85144408974e4edaddf5bc091894ad9d8514440f4554d6baedf5bc0a96ff48cd851444030fbd060aedf5bc0c183b064d85144407d676ac8aedf5bc02663c625d8514440c416cca9aedf5bc0eb1c03b2d7514440ee92dd71afdf5bc09e996038d75144402fca2203afdf5bc0996c9791d5514440184339d1aedf5bc0875dcaafd5514440b394d16daedf5bc0e76b3b12d4514440773705e8addf5bc0ab538ac2d35144407d6a0602aedf5bc07c45b75ed35144404ed2fc31addf5bc0054367e3d2514440a2010693acdf5bc081cea44dd5514440efe3688eacdf5bc0400d2950d5514440
  bbox:
  - -111.4950833
  - 40.6392483
  - -111.4948922
  - 40.6394324
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: a0615442-0b4f-49cc-9e2f-183399232360
  judge_agent: d2d0839a-4f2b-4b65-8110-885de3de2824
  fix_agent: 647aa8e9-ecf1-47be-89c3-749f39b7eb6a
  rejudge_agent: f235e53b-e832-4e20-97fe-14777d31ccf9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Cassidy, James, House (84002245)

## Evidence
1-story frame T/L cottage c.1880 (by addition), gable roofs, unusually long stem-wing with door centred between two double-hung windows, porch spanning east+north sides of stem with slender square piers and straight-post balustrade, paired window with corner blocks/pediment header on cross-wing gable end, rear extension projecting north (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 181.7 m2, margin 59.8; long-stem T/L + rear extension fits trace.
Chosen footprint: GERS ec527910-acac-4b45-844c-ffed603d54e8 (Overture 2026-12-16.0, version
2), area 181.7 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49497929, 40.63936267),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.25 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Added north return of east+north stem porch (open, railed), pediment headers/sills on paired cross-wing/stem windows, corner boards, water-table, cross-wing gable window; denser side/rear rhythm. Oversize 181.7 m2 trace not filled; documented cottage within it.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Cassidy, James, House (84002245)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: 181.7 m2 trace is oversize for the 1-story long-stem T/L cottage; model sits within it rather than filling it, so footprint fit is weak despite point-in match
footprintProblem: too-big
Regression check: Bay rhythm regular (door between windows, paired cross-wing window); silhouette full-scale T/L with rear extension; porch open on piers with balustrade, nothing floating; no flat roof; X-marks are painter triangulation, not geometry
Justification: Massing/openings/features match Section 7 + photo p.1 (long stem, east+north porch, paired gable window); held only on footprint fit below bar.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: 181.7 m2 trace remains oversize for the long-stem T/L cottage; documented house sits within it, footprint fit below bar
footprintProblem: too-big
Regression check: North porch return, headers, corner boards added vs stage 3; bay rhythm regular, no silhouette regression, X-marks painter-only
Justification: East+north porch, paired gable window and rear extension now read; held only on footprint fit.
