---
nrhp_ref: 97001322
name: Thurston--Chase Cabin
state: utah
county: davis
city: Centerville
address: 975 N. Main St.
gers_id: 76bfe30f-d3d7-444e-9e19-9a4d7641b3c6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.88007388
lat: 40.92861645
eave_height_m: 3.0
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001322
anchor:
  lon: -111.88007388
  lat: 40.92861645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d074c0bf52f85bc0a8357282db764440a7e7dd5850f85bc0ba8cf6d3da764440077de9ed4ff85bc065de4f32de7644401195fc3e52f85bc0ac8a15dade764440e2e24d2352f85bc0bddb61b8df7644408d4bb09355f85bc0691f86b1e07644408decef1156f85bc0305bfcb7dc7644402e2f0acc54f85bc0a749df5adc764440e07ab9f454f85bc054ade012db7644407ca477e052f85bc0aef8e17bda764440d074c0bf52f85bc0a8357282db764440
  bbox:
  - -111.8802533
  - 40.9285426
  - -111.8798785
  - 40.9287321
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

# 97001322 — Thurston--Chase Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Thurston-Chase Cabin 1849 one-room hewn log cabin moved 1850s, north front central door, west elevation no openings, large cobble-rock fireplace east elevation pre-1907 small windows each side, vertical-plank gable ends exposed purlins, c.1940s log-sided south addition hip roof exposed rafters small south porch. Photo p.1 viewed (log cabin north facade, snow roof).

## Match decision

Point-in-footprint score 90, 0.0 m, 433 m2; accepted identity but trace is merged/oversize (cabin+addition+garage/neighbours, 31x21 m): model cabin + south addition subset only, remainder not filled. Chosen GERS 76bfe30f-d3d7-444e-9e19-9a4d7641b3c6, score 90.0, dist 0.0 m,
area 433.2 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88007388, 40.92861645), never the NRHP
point [-111.87992262799997, 40.928623111000036]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: siding wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.0 m, total 4.8 m. Eave 3.0/total 4.8 m from Section 7 stories + photo proportions; Overture height 5.508887767791748.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Shrank merged 31x21 m trace to documented one-room cabin (~7.2x5.5 m) + small south log addition; blank west wall, central north door only, large east cobble fireplace seated to ground with chimney on it, small south porch; deleted invented dense windows and north porch. Remainder of trace left unfilled.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001322 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Point-in-footprint identity but merged/oversize 433 m2 trace.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: One-room log cabin modelled as huge long house with many invented windows; blank west wall/central north door/east cobble fireplace lost, chimney floats
footprintProblem: merged
Fix instructions: Model cabin at true small scale within merged trace (subset only), blank west, central door, large east cobble fireplace seated, south log addition/porch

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
Largest discrepancy: East cobble fireplace is an overscale black slab; south log addition/porch crude, log texture only as stripes
footprintProblem: merged
Regression check: Major improvement: shrunk from huge long house to one-room cabin, blank west, central north door, dense windows deleted; fireplace scale/material still wrong.
Justification: Cabin scale/blank west/door now correct in outline, but merged trace and fireplace/addition crudity keep mean at 3.0. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
