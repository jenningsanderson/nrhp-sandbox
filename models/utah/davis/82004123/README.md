---
nrhp_ref: 82004123
name: Layton, John Henry, House
state: utah
county: davis
city: West Layton
address: 683 W. Gentile St.
gers_id: 9451086a-76f0-4fc9-aaa5-845849873af2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.97818944
lat: 41.05991216
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004123
anchor:
  lon: -111.97818944
  lat: 41.05991216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003ad67be099fe5bc0ddd49bacac874440da684afc9bfe5bc037d8e5a5ac874440876aeff89bfe5bc0f003464daa8744406f4562829afe5bc0d8c17751aa874440a5e5f6819afe5bc044786ae4a98744401c78b5dc99fe5bc002b7eee6a98744403ad67be099fe5bc0ddd49bacac874440
  bbox:
  - -111.9782706
  - 41.0598722
  - -111.978141
  - 41.0599571
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004123 — Layton, John Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story red brick L-plan pattern-book house, stone foundation, intersecting gables capped by pyramid roof section, second-story porch in pyramid NW corner, beveled three-part bay east half of facade, one-story porch across west half, rear one-story kitchen gable + c.1918 hip sleeping porch SE, three chimneys (tall ornamented east cross-gable), yellow-brick relieving arches/belt courses, white wood ornament/sunburst gable. Photo p.1 viewed (facade).

## Match decision

Nearest candidate 12.7 m, score 27.3, 90 m2, margin 26.5; accepted assumptively, identity_held: footprint is small for the documented L-plan house (likely main block only, porches/rear wings untraced), so model fills main block + cross gable and does not invent the missing trace. Next candidate 39 m/211 m2 north across Gentile rejected (wrong side/size). Chosen GERS 9451086a-76f0-4fc9-aaa5-845849873af2, score 27.3, dist 12.7 m,
area 90.3 m2, sources ['OpenStreetMap'], name None.
Anchor = footprint ring vertex-mean (-111.97818944, 41.05991216), never the NRHP
point [-111.97818888399996, 41.06007139700006]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 6.2 m, total 9.0 m. Eave 6.2/total 9.0 m from Section 7 stories + photo proportions; Overture height 5.0.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Enlarged pyramid cap at gable intersection, second-story NW porch volume (deck/columns/rail/shed roof), beveled three-part bay (prism, not squared) on east half of facade, one-story porch west half only, yellow-brick belt bands in trim, chimneys seated on ridges; identity/footprint extent remains HELD (90 m2 main-block trace).

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 82004123 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held: score 27.3 assumptive, footprint small; not proven, stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 90 m2 trace is main-block only for documented L-plan house; pyramid cap/second-story porch/beveled bay read weakly
footprintProblem: too-small
Fix instructions: Prove identity/footprint extent before geometry work; enlarge pyramid cap, second-story NW porch, beveled (not squared) bay, yellow-brick bands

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

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 90 m2 trace remains main-block only for documented L-plan house; identity/footprint extent unproven
footprintProblem: too-small
Regression check: Improved vs stage 3 (pyramid cap, beveled bay, second-story porch, belt bands; dense side windows cut); no new complexity-without-evidence.
Justification: Geometry now reads as red-brick pattern-book house with porches/bay/chimneys, but identity-held and footprint-fit 2 bar passage. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
