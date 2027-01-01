---
nrhp_ref: 84002262
name: Durkin, Joseph, House
state: utah
county: summit
city: Park City
address: 22 Prospect Ave.
gers_id: 964baff8-85c4-4f84-bc9e-1d8313f4c792
overture_version: 1
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49364365
lat: 40.63942877
eave_height_m: 4.3
total_height_m: 8.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002262
anchor:
  lon: -111.49364365
  lat: 40.63942877
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005e6adf3799df5bc0cdd545c0d7514440adf9f19796df5bc09ef58480d751444006e6327f96df5bc00e49d2dad9514440b856201f99df5bc0a869bc19da5144405e6adf3799df5bc0cdd545c0d7514440
  bbox:
  - -111.4937267
  - 40.6393891
  - -111.4935606
  - 40.6394684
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
# Durkin, Joseph, House (84002262)

## Evidence
1.5-story frame T/L cottage c.1885, gable roofs, porch spanning all three sides of stem-wing, asymmetrical cross-wing (south roof slope extends low), 2-over-2 window centred on east cross-wing gable over paired 1-over-1 windows with pedimental head, door flanked by window on east stem-wing (Section 7 + photo: steep cross gable, metal roof).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 36.5, 3.5 m, margin only 3.9; 107.7 m2 fits evolved T/L plan.
Chosen footprint: GERS 964baff8-85c4-4f84-bc9e-1d8313f4c792 (Overture 2026-12-16.0, version
1), area 107.7 m2, candidate score 36.5, distance 3.5 m.
Anchor is the footprint ring vertex-mean (-111.49364365, 40.63942877),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.88 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.3 m, total
8.15 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Low asymmetrical south cross-wing slope as one clean plane; third side of stem porch; pediment headers, corner boards. Identity held (margin 3.9).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Durkin, Joseph, House (84002262)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: margin only 3.9; cache proves T/L type, not this trace. Asymmetrical low south cross-wing slope reads as messy intersecting roofs
footprintProblem: unsure-match
Regression check: Porch open wrapping stem-wing; cross-wing paired windows + gable window rhythm present; silhouette full scale; nothing floating; no flat roof; roof shard overlaps are painter sorting of intersecting planes
Justification: Good type/features (3-side porch, pedimental paired windows, metal roof) but identity-held stays HELD; cache does not prove match.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Identity unproven (margin 3.9); cache proves T/L type, not this trace
footprintProblem: unsure-match
Regression check: Low south cross-wing slope now one clean plane and third porch side added vs stage 3; no regression
Justification: Asymmetrical cross-wing, three-side stem porch and pediment heads read; held on identity/footprint despite mean at bar.
