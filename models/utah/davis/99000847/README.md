---
nrhp_ref: 99000847
name: Atkinson, James and Hannah, House
state: utah
county: davis
city: Woods Cross
address: 1510 S 1100 W
gers_id: 7fcc4602-ce2c-4426-985b-72594a8379f9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.91208444
lat: 40.87490964
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000847.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000847.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000847
anchor:
  lon: -111.91208444
  lat: 40.87490964
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b821c66b5efa5bc06d80e37cfb6f44405f1e7c725efa5bc05a4b0169ff6f4440e66be05861fa5bc036d1425dff6f44403f6f2a5261fa5bc0dfc5fb71fb6f4440b821c66b5efa5bc06d80e37cfb6f4440
  bbox:
  - -111.9121916
  - 40.874861
  - -111.912013
  - 40.874982
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000847 — Atkinson, James and Hannah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Adobe/stucco 1.5-story on stone foundation: c.1870 single-cell east-facing, c.1875 central-passage cross-wing north facade, c.1890 second floor Greek Revival cross-wing gable windows, frame kitchen SW, c.1935 Tudor/Cottage appearance east gable four multi-pane casements + paired casements, asymmetrical gable porch roof extension over single-cell entry. Photo p.1 viewed (east gable, casements).

## Match decision

Nearest 20.4 m, score 19.6, 197 m2; identity_held assumptive corner-lot convergence; 423 m2 merged candidate SW rejected oversize. Chosen GERS 7fcc4602-ce2c-4426-985b-72594a8379f9, score 19.6, dist 20.4 m,
area 197.1 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.91208444, 40.87490964), never the NRHP
point [-111.91196296899994, 40.874684708000075]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stucco wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.6 m, total 7.6 m. Eave 4.6/total 7.6 m from Section 7 stories + photo proportions; Overture height 2.954533338546753.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

East Tudor gable with four multi-pane casements + paired casements, phase breaks (single-cell / cross-wing / frame kitchen), asymmetrical gable porch roof extension over single-cell entry, cleaner intersecting gables; identity remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 99000847 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held assumptive corner lot; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: East Tudor gable four multi-pane casements and cross-wing phases absent; roof gables messy
footprintProblem: unsure-match
Fix instructions: Prove identity; east gable casement group, phase breaks (single-cell/cross-wing/kitchen), asymmetrical porch roof extension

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

Re-judge scores: 3/2/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: East Tudor gable blank at az270: four multi-pane casements placed on side elevation; intersecting gables messy
footprintProblem: unsure-match
Regression check: Phase volumes/porch extension added and windows cut, but casement group on wrong elevation is a stage-5 defect.
Justification: Stucco cross-wing massing plausible; signature east-gable casements absent where documented and identity unproven. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
