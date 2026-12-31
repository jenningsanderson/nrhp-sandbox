---
nrhp_ref: 99000846
name: Stayner--Steed House
state: utah
county: davis
city: Farmington
address: 79 S 100 E
gers_id: 45b16023-7d9b-48fa-b20b-43d463f07a45
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.88505364
lat: 40.97925381
eave_height_m: 4.0
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000846.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000846.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000846
anchor:
  lon: -111.88505364
  lat: 40.97925381
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d6a65604a4f85bc0bbf1eec8587d444095449b88a3f85bc0fcb26ac6587d444018c79283a3f85bc05a9bc6f65a7d444052d90b60a5f85bc0c0d600005b7d4440c3352d67a5f85bc068df26ed577d4440ab07cc43a6f85bc0509d58f1577d44401c64ed4aa6f85bc0db30afc8547d44403be2900da4f85bc0b7b6f0bc547d4440d6a65604a4f85bc0bbf1eec8587d4440
  bbox:
  - -111.8851497
  - 40.9791485
  - -111.8849801
  - 40.9793396
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000846 — Stayner--Steed House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1870 1.5-story fieldstone salt-box/hall-parlor, symmetrical west facade three-bay central door flanked windows, low-pitch roof rear lean-to same pitch extending both sides with projecting wings, simple cornice/frieze, small gabled porch covers metal posts, south gable attic doorway. Photo p.1 viewed (west entry through trees).

## Match decision

Point-in-footprint score 90, 0.0 m, 214 m2; accepted. Chosen GERS 45b16023-7d9b-48fa-b20b-43d463f07a45, score 90.0, dist 0.0 m,
area 214.1 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88505364, 40.97925381), never the NRHP
point [-111.88511158699998, 40.979209651000076]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.0 m, total 6.6 m. Eave 4.0/total 6.6 m from Section 7 stories + photo proportions; Overture height 4.56157922744751.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Salt-box profile: main block + rear lean-to at same pitch extending both sides with projecting wings, small gabled porch on thin metal posts, south attic doorway in gable, three-bay west facade; cut dense side windows.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 99000846 (Utah UT-15, Davis County)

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
Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Salt-box rear lean-to/wings and small gabled porch absent; long bar with dense windows
footprintProblem: none
Fix instructions: Saltbox profile, lean-to extending both sides with projecting wings, gabled porch on metal posts, south attic doorway, cut side windows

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

Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Projecting lean-to wings are cream, not fieldstone; salt-box rear profile weak at az90/180
footprintProblem: none
Regression check: Improved (3-bay west facade, gabled porch on posts, attic doorway, sparse windows); wing material wrong.
Justification: Az270 facade matches photo entry/porch; stone palette of main block good, but wings/profile keep mean below bar. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
