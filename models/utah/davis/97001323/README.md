---
nrhp_ref: 97001323
name: Walton, Franklin and Amelia, House
state: utah
county: davis
city: Centerville
address: 98 West 280 South
gers_id: 184a22c2-e27d-42fb-9644-0e6261f292c9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.8810114
lat: 40.91477798
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001323
anchor:
  lon: -111.8810114
  lat: 40.91477798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005d5727c261f85bc0ca4ee4ee187544403e6656a563f85bc0949746dd187544405cad139763f85bc0e9e9c83615754440b03e79b361f85bc08ae18f47157544405d5727c261f85bc0ca4ee4ee18754440
  bbox:
  - -111.8810819
  - 40.9147099
  - -111.8809632
  - 40.9148234
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001323 — Walton, Franklin and Amelia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1916 Prairie School bungalow: brick stretcher walls raked joints, projecting brick course halfway separating stucco upper walls, cove molding, large front porch two battered columns + lower west porch, three multi-light French doors porch to living room, Prairie casement windows (32, mostly 22x49.5 in), plastered eaves, hip roof aluminum shingles, two chimneys, 1500 sq ft main floor. Photo p.1 viewed (porch, battered piers, hip roof).

## Match decision

REASSIGNED identity_held: nearest 19.4 m/134 m2 wide-shallow trace north rejected (garage/neighbour form); this 120 m2 footprint 22.4 m east matches 1500 sq ft main floor and house proportions, accepted assumptively. Chosen GERS 184a22c2-e27d-42fb-9644-0e6261f292c9, score 17.6, dist 22.4 m,
area 119.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.8810114, 40.91477798), never the NRHP
point [-111.88128221999995, 40.91473997400004]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.6 m, total 5.8 m. Eave 3.6/total 5.8 m from Section 7 stories + photo proportions; Overture height 4.697115421295166.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Battered porch piers (tapered stacks), two-tone walls (brick lower, stucco upper in trim above projecting course), three French doors to porch, Prairie casement rhythm grouped, lower west porch, chimneys seated through hip slope; identity remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001323 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held reassignment by size/form; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/3/2/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Battered porch piers, stucco upper walls over brick, French doors/Prairie casements absent; chimney detaches from roof slope
footprintProblem: unsure-match
Fix instructions: Prove identity; battered piers, two-tone brick/stucco band, French doors, Prairie casement rhythm, seat chimneys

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

Re-judge scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Battered porch piers and three French doors not legible; identity unproven
footprintProblem: unsure-match
Regression check: Two-tone brick/stucco band and Prairie casement grouping improved; piers/doors remain thin.
Justification: Prairie hip-roof massing and two-tone walls read; signature porch detail weak and identity-held. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
