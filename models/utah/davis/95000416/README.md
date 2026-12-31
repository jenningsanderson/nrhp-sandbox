---
nrhp_ref: 95000416
name: Knowlton, George Quincy, House
state: utah
county: davis
city: Farmington
address: 93 E. 400 North
gers_id: 0bd3bde3-3295-4f59-bacb-1cf04bb116f2
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.8857453
lat: 40.98675256
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000416
anchor:
  lon: -111.8857453
  lat: 40.98675256
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001c3f541ab1f85bc091f936b34c7e44403c4aca82aef85bc0c782c2a04c7e44400caf2479aef85bc09cf7a4b84f7e4440eda3ae10b1f85bc0d1ae42ca4f7e44401c3f541ab1f85bc091f936b34c7e4440
  bbox:
  - -111.8858095
  - 40.9867135
  - -111.885649
  - 40.98681
publishable: false
footprint_problem: unsure-match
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000416 — Knowlton, George Quincy, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1907 red brick 1.5-story Victorian Eclectic, side-passage plan narrow end to street, south facade shingled gable end with casements in decorative arch, tripartite window leaded transom segmental arch, recessed entrance Doric column SE corner, east bay + shingled dormer double casement, rubble foundation, small 1970 rear concrete-block addition. Photo p.1 viewed (south gable facade + porch).

## Match decision

REASSIGNED identity_held: NRHP point/candidate (score 90 point-in) sit ~500 m north of 93 E 400 North (Farmington grid: 400 North lat ~40.9868 from 300/500-North records); that footprint rejected despite score. This 139 m2 footprint at the 400-North/100-East corner area, narrow-end south, accepted assumptively by address-grid convergence. Chosen GERS 0bd3bde3-3295-4f59-bacb-1cf04bb116f2, score None, dist None m,
area 139.2 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.8857453, 40.98675256), never the NRHP
point [-111.88503768199996, 40.99146134600005]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.8 m, total 6.6 m. Eave 3.8/total 6.6 m from Section 7 stories + photo proportions; Overture height 4.288812637329102.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Narrow-end south gable emphasised (narrower main rect, shingled gable in roof material with arch casements), tripartite window + leaded transom, recessed SE Doric entry, east beveled bay + larger shingled dormer, rear addition distinct; identity remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 95000416 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held reassignment NOT proven: grid is strong (anchor lat 40.98675 vs Richards 386N 40.98669; 93E400N address, sidewalk marker in nomination) and NRHP point ~500 m north is clearly wrong, but no independent coords/name evidence ties this specific 139 m2 footprint; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Narrow-end south gable, shingled gable/casements, tripartite window and recessed Doric entry not legible; model reads wide block
footprintProblem: unsure-match
Fix instructions: Prove identity first; then narrow-end emphasis, shingle material on gable/dormer, tripartite+leaded transom, east bay, recessed SE entry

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
Largest discrepancy: Narrow-end south gable/shingled casements/tripartite window still not legible; identity unproven
footprintProblem: unsure-match
Regression check: East bay/dormer/entry added, windows sparse; gable material distinction not achieved (red dormer/gable).
Justification: Red-brick 1.5-story massing plausible, but signature south facade features and identity remain unproven. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
