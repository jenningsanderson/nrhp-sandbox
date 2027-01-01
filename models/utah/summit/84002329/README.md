---
nrhp_ref: 84002329
name: Kimball, Ernest Lynn, House
state: utah
county: summit
city: Park City
address: 911 Empire Ave.
gers_id: cb24172f-7929-4a2e-b1ff-a9683d799dfa
overture_version: 1
status: held
held_reason: held pending review
identity_held: false
lon: -111.50158692
lat: 40.6473069
eave_height_m: 3.9
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002329
anchor:
  lon: -111.50158692
  lat: 40.6473069
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d6e5948018e05bc06618d23cdb524440e131f26819e05bc03cef1010dd5244400447b87f1be05bc03de1dbaada5244402e9bef961ae05bc0670a9dd7d8524440d6e5948018e05bc06618d23cdb524440
  bbox:
  - -111.5016784
  - 40.6472425
  - -111.5014955
  - 40.6473713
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
  fix_agent: 647aa8e9-ecf1-47be-89c3-749f39b7eb6a
  rejudge_agent: f235e53b-e832-4e20-97fe-14777d31ccf9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Kimball, Ernest Lynn, House (84002329)

## Evidence
1-story frame pyramid-house variant c.1895, truncated hip roof, irregular Victorian form: small hip-roof bay projecting off main block, entrance south set back under corner porch, asymmetrical front openings (long narrow double-hung, paired double-hung, two small single-pane), pediment window heads south+east, three small porches (northeast, southeast front-door, southwest enclosed by 1907) with lathe-turned piers, brackets, spindle bands, straight-post balustrades (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 104.1 m2, margin 54.5; pyramid variant + corner porches fits trace.
Chosen footprint: GERS cb24172f-7929-4a2e-b1ff-a9683d799dfa (Overture 2026-12-16.0, version
1), area 104.1 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.50158692, 40.64730690),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.93 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.35 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Irregular Victorian form restored: projecting hip-roof bay full scale, three open corner porches (NE/SE/SW), asymmetrical openings (paired + small single-pane + bay long window), pediment heads S+E, brackets, corner boards, denser rhythm.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Kimball, Ernest Lynn, House (84002329)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3/3/2.5/3/4 = 3.10
Verdict: HELD
Largest discrepancy: Irregular Victorian form largely lost: hip-roof bay, corner porches (NE/SE/SW), pediment heads and asymmetrical openings reduce to a plain blue hip-roof box with sparse windows
footprintProblem: none
Regression check: Hip silhouette full scale; bay rhythm too regular/sparse vs documented asymmetry; porches open where present; nothing floating; no flat roof
Justification: Point-in footprint fit is strong (104.1 m2), but features below 3 hold the model.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 4/3.5/4/3/4 = 3.70
Verdict: PASS
Largest discrepancy: Blue wall palette conjectural; pediment/bracket detail simplified
footprintProblem: none
Regression check: Hip-roof bay, three corner porches and asymmetrical openings restored vs plain stage-3 box; complexity evidence-based, no regression
Justification: Irregular Victorian pyramid variant now identifiable; point-in footprint fit strong.
