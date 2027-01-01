---
nrhp_ref: 84002279
name: Harris, William H., House
state: utah
county: summit
city: Park City
address: 39 King Rd.
gers_id: 32d73fd2-9a21-415f-9e70-ca30f2d094ad
overture_version: 2
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49465311
lat: 40.63956158
eave_height_m: 3.8
total_height_m: 7.1499999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002279
anchor:
  lon: -111.49465311
  lat: 40.63956158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a3699ac1a9df5bc0f58a02d8db514440febd6fd7a6df5bc0fb1f60adda5144401c7bf65ca6df5bc0ee7fdb6edd514440cea96400a8df5bc0caeb7717de5144401ba3d00da8df5bc0b85274c9dd5144404adfb595a8df5bc083f7faffdd514440dfb595a8a8df5bc041ac4896dd514440afa4260ba9df5bc095d8b5bddd514440df56d526a9df5bc01ea8531edd5144400949b082a9df5bc01ed66542dd514440a3699ac1a9df5bc0f58a02d8db514440
  bbox:
  - -111.4947361
  - 40.639486
  - -111.494529
  - 40.6395902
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
# Harris, William H., House (84002279)

## Evidence
1-story frame T/L cottage c.1885, gable roofs, stem-wing roof sloping low at rear (saltbox-like), porch spanning east side of stem-wing with slender square piers/straight-post balustrade, two 2-over-1 windows in cross-wing gable end, door in north side of cross-wing, door+paired 1-over-1 windows on stem-wing, third door+window in north gable end, tiny shed extension at southwest rear (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 27.4 (<34), 12.6 m, 132.4 m2 fits T/L + tiny shed; adjacent Cassidy trace (33 King) is a different ref, not claimed here.
Chosen footprint: GERS 32d73fd2-9a21-415f-9e70-ca30f2d094ad (Overture 2026-12-16.0, version
2), area 132.4 m2, candidate score 27.4, distance 12.6 m.
Anchor is the footprint ring vertex-mean (-111.49465311, 40.63956158),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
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

## Stage 5 fix round
Saltbox low rear stem slope one clean plane; third door+window north gable end; headers, corner boards, denser rhythm. Identity held (27.4).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Harris, William H., House (84002279)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: score 27.4 (<34), 12.6 m; cache does not prove this 132.4 m2 trace is the house
footprintProblem: unsure-match
Regression check: T/L saltbox-stem silhouette full scale; cross-wing pair + stem door/window rhythm regular; east porch open with balustrade; nothing floating; no flat roof
Justification: Type and porch match Section 7/photo, but identity-held stays HELD explicitly.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (score 27.4, 12.6 m); cache does not prove 132.4 m2 trace
footprintProblem: unsure-match
Regression check: Saltbox rear slope cleaned to one plane, third door/window added vs stage 3; no regression
Justification: T/L form, east stem porch and cross-wing windows read; identity-held.
