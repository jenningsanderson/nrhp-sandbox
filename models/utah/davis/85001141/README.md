---
nrhp_ref: 85001141
name: Haight, Hector C., House
state: utah
county: davis
city: Farmington
address: 208 N. Main St.
gers_id: 1b0487d3-3811-4b8a-af89-1b3a2c196b7e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.88724301
lat: 40.9840489
eave_height_m: 6.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001141
anchor:
  lon: -111.88724301
  lat: 40.9840489
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006958e773c9f85bc0450da661f87d44400434b67cc9f85bc00cd352d4f47d4440459671f8c9f85bc0ca11d7d6f47d44401612d500caf85bc00db1b096f17d444006854199c6f85bc0ae7a6583f17d44406ba97290c6f85bc04dc2e0f5f47d444035be8ae7c7f85bc0897e6dfdf47d4440644227dfc7f85bc0e0d16b58f87d44406958e773c9f85bc0450da661f87d4440
  bbox:
  - -111.8873293
  - 40.9839329
  - -111.8871194
  - 40.9841425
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

# 85001141 — Haight, Hector C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1857 two-story adobe double-cell house facing west + c.1870 two-story rear wing perpendicular, 6-over-6 windows, two doors each floor flanked by windows, two-story full-width front porch shed roof from main roofline with paired columns/decorative panels/balustrades (rebuilt 1984), two-story porch south side of rear wing, aluminum siding over adobe (white clapboard appearance), c.1970 one-story north addition/garage. Photos: p.1 interior door to porch; exterior form from Section 7 (inference labelled).

## Match decision

Score 39.6, 0.4 m, 293 m2, margin 11.8; accepted. Footprint merges house+rear wing+north addition; model main block + rear wing subset, does not fill whole trace. Chosen GERS 1b0487d3-3811-4b8a-af89-1b3a2c196b7e, score 39.6, dist 0.4 m,
area 293.3 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88724301, 40.9840489), never the NRHP
point [-111.88719727499995, 40.98405803800006]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: siding wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 6.0 m, total 8.4 m. Eave 6.0/total 8.4 m from Section 7 stories + photo proportions; Overture height 5.216380596160889.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Built signature two-story full-width west porch as a volume: paired columns both levels, balustrade rails, decorative panels, shed roof from main roofline; two doors per floor explicit; rear wing and one-story north addition separated with phase breaks; cut dense side windows.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 85001141 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Score 39.6 accepted; merged trace subset modelled. Exterior from Section 7 (photo interior).

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Signature two-story full-width porch (paired columns/balustrades) reduced to thin slabs; rear wing/north addition merged
footprintProblem: merged
Fix instructions: Build two-story porch volume with paired columns/panels/balustrade, separate rear wing and north addition, two doors/floor explicit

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
Largest discrepancy: Two-story porch columns/balustrades still thin lines at az270; rear wing/north addition cream and partly detached-looking
footprintProblem: merged
Regression check: Porch volume/doors added and dense windows cut, but phase volumes separated into cream blocks with gaps at az90/180.
Justification: White two-story form and porch present in outline only; merged trace and weak signature porch keep it held. Exterior evidence is text-only (photo is interior). Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
