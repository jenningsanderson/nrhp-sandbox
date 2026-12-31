---
nrhp_ref: 84002172
name: Capener, William, House
state: utah
county: davis
city: Centerville
address: 252 N. 400 East
gers_id: 108cce13-595b-4e39-b8e3-c219c75a5e59
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.87200288
lat: 40.91982204
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002172
anchor:
  lon: -111.87200288
  lat: 40.91982204
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de904605cef75bc0534abec8ba754440cc6a7011cef75bc03f575bb1bf75444072193735d0f75bc0861dc6a4bf754440b9dfa128d0f75bc02fd0ffbcba754440de904605cef75bc0534abec8ba754440
  bbox:
  - -111.872083
  - 40.9197613
  - -111.8719495
  - 40.9199125
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002172 — Capener, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1875 rock house 33'7 x 52'1: symmetrical west facade, two-story central section flanked by identical one-story hip-roofed wings, U-shaped hip roof wrapping central block, 2-over-2 windows, boxed Greek Revival cornice returns on central gable, screened summer porch SE niche, dormers added 1982-83 rear/flanking hips. Photo p.1 viewed (west facade, central block + wings + porch).

## Match decision

Point-in-footprint score 90, 0.0 m, 182 m2; accepted. Chosen GERS 108cce13-595b-4e39-b8e3-c219c75a5e59, score 90.0, dist 0.0 m,
area 181.8 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87200288, 40.91982204), never the NRHP
point [-111.87196824499995, 40.91985542000003]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.4 m, total 6.4 m. Eave 3.4/total 6.4 m from Section 7 stories + photo proportions; Overture height 4.180720806121826.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Raised two-story central block clear of one-story hip wings (separate wing hips, U-roof reading), Greek Revival cornice returns on central west gable, screened SE porch, rear dormers only; cut dense windows.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 84002172 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Point-in-footprint, accepted.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Two-story central block barely rises above one-story wings; overlapping hip roofs muddle U-roof
footprintProblem: none
Fix instructions: Raise/clarify central block and its gable/cornice returns, separate wing hips, screened SE porch, rear dormers only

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

Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Full-width front porch roof/columns of photo barely present; wing dormers sit on facade hips
footprintProblem: none
Regression check: Improved (central block raised clear of wings, separate hips, cornice returns); openings regular, no regression.
Justification: Az270 facade matches photo: two-story stone centre (3 upper windows, central door) flanked by one-story wings; stone palette and point-in footprint fit. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
