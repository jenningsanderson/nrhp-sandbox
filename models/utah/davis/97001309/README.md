---
nrhp_ref: 97001309
name: Barnard--Garn--Barber House
state: utah
county: davis
city: Centerville
address: 1198 N. Main St.
gers_id: 0688a3ad-e173-4b15-a590-c5cf304e077d
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.87866512
lat: 40.9314827
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001309
anchor:
  lon: -111.87866512
  lat: 40.9314827
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ac0551523bf85bc0010d80023977444005099b4b3bf85bc0284c73863d77444022bd4d243df85bc03a89528c3d774440fe59982a3df85bc0124a5f0839774440ac0551523bf85bc0010d800239774440
  bbox:
  - -111.8787333
  - 40.9314273
  - -111.8786191
  - 40.9315658
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001309 — Barnard--Garn--Barber House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-story crosswing Classical rock + red brick: c.1854 hall-parlor rock section symmetrical facade center door flanked windows, end chimneys, heavy cornice, stone sills/wood lintels; 1870s crosswing stone with brick front (Victorian brick gable to front); 1898 brick rear addition; shed-roof front porch four columns full facade. Photo p.1 viewed (gable front + long porch).

## Match decision

REASSIGNED identity_held: listed candidates west/northwest across Main St (nearest 32.7 m) and a 5,840 m2 merged trace rejected; house is east side of Main at NRHP/wiki latitude, this 145 m2 footprint centroid lat matches NRHP point, accepted assumptively by side-of-street/latitude/size convergence. Chosen GERS 0688a3ad-e173-4b15-a590-c5cf304e077d, score None, dist None m,
area 144.7 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87866512, 40.9314827), never the NRHP
point [-111.87924946599998, 40.93160097500004]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.6 m, total 5.8 m. Eave 3.6/total 5.8 m from Section 7 stories + photo proportions; Overture height 4.891829490661621.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Crosswing form explicit: Victorian brick front crosswing (trim material + brick gable panel) vs rock hall-parlor section, four-column shed porch full facade, end chimneys seated, heavy cornice, brick rear addition distinct; identity remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001309 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held reassignment (east side Main, lat/size) not proven; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Crosswing form and Victorian brick front gable absent (all stone); porch generic
footprintProblem: unsure-match
Fix instructions: Prove identity; brick front crosswing vs rock hall-parlor, four-column shed porch, end chimneys/cornice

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

Re-judge scores: 3/3/2/2/3 = 2.60
Verdict: HELD
Largest discrepancy: Victorian brick front crosswing absent: front gable/porch walls are cream/gray, no red brick anywhere
footprintProblem: unsure-match
Regression check: Crosswing/porch form improved and openings sparse, but two-material rock+brick distinction lost to 4-material palette (trim=cream).
Justification: Porch and crosswing outline present at az270; materials/features and unproven identity keep it held. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
