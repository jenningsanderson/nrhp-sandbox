---
nrhp_ref: 83004402
name: Fielding Garr Ranch
state: utah
county: davis
city: Antelope Island
address: Off UT 127
gers_id: 72c19435-df52-4935-bb20-7b0c1c4be352
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -112.16733868
lat: 40.92540094
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004402.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004402.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004402
anchor:
  lon: -112.16733868
  lat: 40.92540094
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bb97a02bb60a5cc023cacd267676444067c4bb12b70a5cc04feb91617076444056d5cbefb40a5cc0d98c1d9e6f764440aaa8b008b40a5cc0ac6b596375764440bb97a02bb60a5cc023cacd2676764440
  bbox:
  - -112.1674239
  - 40.9252813
  - -112.1672384
  - 40.9254807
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

# 83004402 — Fielding Garr Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Fielding Garr Ranch main house 1849: one-story adobe double-pen, gently sloping gable, two-door symmetrical facade window-door-door-window, large gable-end fireplace chimneys, rear lean-to three rooms, late-19th-c. adobe room added north end continuing door-window pattern; outbuildings (milk/spring house, barn, blacksmith) are separate footprints, not modelled. Photo p.1 viewed (long low facade under porch roof).

## Match decision

Point-in-footprint score 90, 0.0 m, 225 m2; accepted as main house (complex: matched building only). Chosen GERS 72c19435-df52-4935-bb20-7b0c1c4be352, score 90.0, dist 0.0 m,
area 225.4 m2, sources ['OpenStreetMap'], name None.
Anchor = footprint ring vertex-mean (-112.16733868, 40.92540094), never the NRHP
point [-112.16729682199997, 40.92535110600005]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stucco wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.4 m, total 5.2 m. Eave 3.4/total 5.2 m from Section 7 stories + photo proportions; Overture height None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Full-length south porch roof on posts with rail; explicit window-door-door-window facade; gentle gable (not hip) with trim gable ends; north adobe room as lower phase with break band and continuing door-window pattern; rear lean-to on east; cut dense side windows. Outbuildings not modelled.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 83004402 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Point-in-footprint main house; outbuildings excluded.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Long front porch roof and window-door-door-window rhythm not legible; roof reads hip-like
footprintProblem: none
Fix instructions: Add full porch roof on posts, make two central doors explicit, flatten gable pitch/ends, show north adobe room break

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
Largest discrepancy: Window-door-door-window facade rhythm still not legible at any azimuth; north adobe room break weak
footprintProblem: none
Regression check: Improved (full porch roof/posts, gentle gable not hip, rear lean-to, sparse openings); no regression.
Justification: Long low adobe double-pen with porch and end chimneys is convincing in massing/materials, but signature two-door rhythm and phase break remain illegible, mean below bar. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
