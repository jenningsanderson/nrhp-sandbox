---
nrhp_ref: 97001321
name: Streeper, William Henry and Mary, House
state: utah
county: davis
city: Centerville
address: 1020 N. Main St.
gers_id: c6f01d1e-f97d-4202-904e-9ee9867cf637
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.88143274
lat: 40.92961246
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001321
anchor:
  lon: -111.88143274
  lat: 40.92961246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ffed0d196af85bc0b368f0adfe764440c4488a236af85bc0854ce8e4fb764440cb0e965668f85bc07914f8d4fb76444006b4194c68f85bc03cf0d69efe764440ffed0d196af85bc0b368f0adfe764440
  bbox:
  - -111.8814782
  - 40.9295603
  - -111.8813658
  - 40.9296472
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001321 — Streeper, William Henry and Mary, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1870/c.1880 1.5-story cross-wing Second Empire + Classical stone, granite quoins, west mansard-roof front with flat-roof bay windows each side of central door (balustrades/porch removed), three mansard dormers, rear Classical pitched-gable wing. Photo p.1 viewed (west mansard facade, twin bays, 3 dormers).

## Match decision

Score 34.7, 5.3 m, 87 m2, margin 8.2; accepted. Footprint likely mansard front block only (rear wing in larger south candidate not claimed); model front block + bays, rear wing simplified within trace. Chosen GERS c6f01d1e-f97d-4202-904e-9ee9867cf637, score 34.7, dist 5.3 m,
area 86.9 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88143274, 40.92961246), never the NRHP
point [-111.88135974699998, 40.929512963000036]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.8 m, total 7.8 m. Eave 4.8/total 7.8 m from Section 7 stories + photo proportions; Overture height 4.230856418609619.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

True Second Empire mansard profile (steep frustum slope + flat deck + shallow cap, not hip) with three dormers on facade slope, twin flat-roof bay windows flanking door with balustrade rails, granite quoins, rear Classical wing distinct within trace (rear wing extent still simplified - footprint is front block).

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001321 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Score 34.7 accepted; footprint front block only.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Second Empire mansard rendered as hip roof; flat-roof bay windows/balustrades weak, rear wing missing
footprintProblem: too-small
Fix instructions: True mansard profile with three dormers on facade slope, twin bay windows flanking door, rear Classical wing or flag omission

Regression/detail check: candidate.gltf is byte-identical to rounds/stage-3.gltf;
stages 1-3 only, no prior judge round to regress from. Detail pass vs Section
7/photo silhouette (porches, dormers, chimneys, gables, signature features)
is reflected in features score above; no complexity-without-evidence beyond
dense regular side windows noted where applicable. Pass bar mean>=3.5, no
category <3, footprint>=3; identity-held models stay HELD unless proven.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Evidence: cache-ut15
nomination Text/Photos p.1 thumb (97001324 text-only, photo not digitized;
85001141 photo interior, exterior from Section 7), README evidence/fix claim,
rounds/stage-5.gltf rendered az0 (contact sheet) + az90/az180/az270 elevations,
palette from glTF materials (wall/roof/trim/accent only — second-phase
materials collapse to cream trim, capping materials where phases differ);
candidate.gltf hash-identical to rounds/stage-5.gltf. Window shards in the
painter renderer not counted; invented/blank elevations counted.

Re-judge scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Rear Classical wing simplified within front-block footprint; bay windows flat gray
footprintProblem: too-small
Regression check: Improved (true mansard frustum, three facade dormers, twin bays with balustrades, quoins); no regression.
Justification: Az270 mansard facade matches photo (3 dormers, twin bays flanking door); stone palette adequate, footprint fit 3 despite simplified rear wing. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
