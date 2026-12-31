---
nrhp_ref: 97001313
name: Ford--Rigby House
state: utah
county: davis
city: Centerville
address: 1592 N. Main St.
gers_id: fde75b43-86c6-4803-a3f2-f4bacb4a990c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.88047705
lat: 40.94091135
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001313
anchor:
  lon: -111.88047705
  lat: 40.94091135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000b9162d405bf85bc08b93b1906f78444048e81d5d5bf85bc0b54071b66f7844406027501f5cf85bc0aa6add616e784440d2167c3f5af85bc0b16197f26b784440f0bcf9b259f85bc09f6637e96c784440ead1af0859f85bc0b794980c6c7844400fc5d3e157f85bc06e522c126e784440df0f898c58f85bc0ebe3a1ef6e7844406ed0a80a57f85bc0ae916e95717844403e2fcb8d58f85bc0efd6e88b7378444038b4120459f85bc0bf3edfbb72784440baa9375959f85bc0e947c32973784440a8c5e0615af85bc03df031587178444055b07c4c5af85bc00e3e833c71784440b9162d405bf85bc08b93b1906f784440
  bbox:
  - -111.8806227
  - 40.9407943
  - -111.8803126
  - 40.9410262
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001313 — Ford--Rigby House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1883 1.5-story brick cross-wing, stone foundation, 2-over-2 windows wood lintels/sills, heavy wooden cornice, Doric columns/pilasters shed porch west facade, two brick chimneys one per wing, c.1920s saltbox rear addition south wing wrapping north gable, arched vent south peak. Photo p.1 viewed (west cross gable + porch).

## Match decision

Point-in-footprint score 90, 0.0 m, 342 m2; accepted (merged wings/addition subset modelled). Chosen GERS fde75b43-86c6-4803-a3f2-f4bacb4a990c, score 90.0, dist 0.0 m,
area 342.2 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88047705, 40.94091135), never the NRHP
point [-111.88056035999995, 40.94086947900007]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.6 m, total 7.4 m. Eave 4.6/total 7.4 m from Section 7 stories + photo proportions; Overture height 5.360911846160889.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Rebuilt as true 1.5-story cross-wing: raised west gable wing + north-south wing at different heights, Doric shed porch with full columns/rail, saltbox rear addition wrapping north gable, arched south-peak vent, one seated chimney per wing; cut dense windows.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001313 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Point-in-footprint, merged wings.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: 1.5-story cross-wing reads squat one-story wide block; cross gable/saltbox rear/arched vent lost
footprintProblem: merged
Fix instructions: Rebuild cross-wing massing with raised gables, Doric shed porch, saltbox rear wrapping north gable, arched vent, chimneys per wing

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

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Cream saltbox rear addition blank and overscale; cross-wing/saltbox junction messy at az90/180
footprintProblem: merged
Regression check: Raised cross gable/Doric porch/vent improved; saltbox material/openings regressed to blank cream volume.
Justification: Brick cross-wing reads at az270, but merged phases and blank addition keep it at 3.0. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
