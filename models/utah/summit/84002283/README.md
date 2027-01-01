---
nrhp_ref: 84002283
name: Hinsdill, Henry M., House
state: utah
county: summit
city: Park City
address: 662 Norfolk St.
gers_id: 518780e2-4e37-43ff-abbc-4c272f915fb9
overture_version: 2
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49929275
lat: 40.6461711
eave_height_m: 3.8
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002283.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002283.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002283
anchor:
  lon: -111.49929275
  lat: 40.6461711
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dcc1e336f5df5bc0a4a3c112b4524440b9ac1d20f3df5bc0b5222015b5524440c56e449cf3df5bc02b7b5c65b7524440e8830ab3f5df5bc01afcfd62b6524440dcc1e336f5df5bc0a4a3c112b4524440
  bbox:
  - -111.4993713
  - 40.6461204
  - -111.4992142
  - 40.6462218
publishable: false
footprint_problem: unsure-match
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: identity assumptive/provisional — see README match decision
  sculptor_agent: a0615442-0b4f-49cc-9e2f-183399232360
  judge_agent: d2d0839a-4f2b-4b65-8110-885de3de2824
  fix_agent: 647aa8e9-ecf1-47be-89c3-749f39b7eb6a
  rejudge_agent: f235e53b-e832-4e20-97fe-14777d31ccf9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Hinsdill, Henry M., House (84002283)

## Evidence
1-story hall-and-parlor variant c.1893, gable roof, asymmetrical facade (two windows one side of door, single window angled in northeast corner), porch spanning facade wrapping northeast corner to shed-extension door, rear shed extension, originally single-wall construction (Section 7 + photo: raised porch/deck on slope).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 15.3, 24.7 m (within 25 m limit), 92.6 m2 fits hall-and-parlor variant + rear shed; nomination text address (663 Woodside) differs from NRHP address (662 Norfolk), adding uncertainty.
Chosen footprint: GERS 518780e2-4e37-43ff-abbc-4c272f915fb9 (Overture 2026-12-16.0, version
2), area 92.6 m2, candidate score 15.3, distance 24.7 m.
Anchor is the footprint ring vertex-mean (-111.49929275, 40.64617110),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.88 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
7.05 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Angled NE-corner window as diagonal corner face full scale; asymmetrical facade (two windows one side of door); balustrade, headers, corner boards. Identity held (15.3, address discrepancy).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Hinsdill, Henry M., House (84002283)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven: score 15.3 at 24.7 m and nomination address (663 Woodside) differs from NRHP address (662 Norfolk); cache does not prove this trace. Asymmetrical facade with angled NE-corner window is weak in the model.
footprintProblem: unsure-match
Regression check: Hall-and-parlor variant silhouette full scale; facade bay rhythm asymmetrical in intent; porch open wrapping NE corner to shed door (thin roof shards are painter sorting, posts grounded); raised deck on slope, nothing floating; no flat roof.
Justification: Fair type/porch model, but identity-held stays HELD explicitly; cache does not prove the match.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven (score 15.3, 24.7 m; 663 Woodside vs 662 Norfolk address discrepancy)
footprintProblem: unsure-match
Regression check: Angled NE-corner window and asymmetrical facade strengthened vs stage 3; rhythm intentional, no regression
Justification: Asymmetrical facade, wrap porch and rear shed read; identity-held.
