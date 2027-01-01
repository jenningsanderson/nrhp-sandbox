---
nrhp_ref: 97001316
name: Kilbourn--Leak House
state: utah
county: davis
city: Centerville
address: 170 North 200 East
gers_id: aa255876-1644-4702-821e-ea901a1c8029
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.87605036
lat: 40.91934964
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001316
anchor:
  lon: -111.87605036
  lat: 40.91934964
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e655421c10f85bc0c0d5952aac7544409e78ce1610f85bc0ad0210d2ae7544401a7739db12f85bc0fafb7bdfae7544402cb418e112f85bc00dcf0138ac754440e655421c10f85bc0c0d5952aac754440
  bbox:
  - -111.8761523
  - 40.9193166
  - -111.875982
  - 40.9193992
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001316 — Kilbourn--Leak House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1867 two-story rectangular Classical rock house faces west parallel 200 East, gable roof, sandstone quoins west facade corners, symmetrical facade, hipped front porch two round classical columns on slab, scallop fascia board, first-floor divided-light windows decorative gables, two circular second-floor facade windows + central glass-block stair window (1940s), one-story rear addition full width hip/shed roof. Photo p.1 viewed (west/south, circular window).

## Match decision

REASSIGNED identity_held: top candidate (38.1, 288 m2 L-shaped south) rejected as oversize neighbour; this 127 m2 rectangular 14x9 m footprint 3.6 m from point matches documented two-story rectangular block + rear addition form. Margin was only 1.7, hence held. Chosen GERS aa255876-1644-4702-821e-ea901a1c8029, score 36.4, dist 3.6 m,
area 127.3 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87605036, 40.91934964), never the NRHP
point [-111.87599849799994, 40.919284377000054]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 6.0 m, total 8.6 m. Eave 6.0/total 8.6 m from Section 7 stories + photo proportions; Overture height 5.066976547241211.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Two circular second-floor facade windows (disc) + central glass-block stair window (trim), scallop fascia band, hipped porch on two round columns with rail, gable roof, sandstone quoins, rear addition phase break; deleted invented facade row-2 rectangles. Identity remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001316 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held reassignment, margin 1.7; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Circular second-floor windows/glass-block stair window absent; hipped porch tiny, roof hip-like vs gable
footprintProblem: unsure-match
Fix instructions: Prove identity; circular windows, scallop fascia, two round porch columns, gable roof, rear addition break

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

Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: HELD
Largest discrepancy: Identity unproven (assumptive match); rear addition cream
footprintProblem: unsure-match
Regression check: Improved (two circular facade windows, glass-block centre, hipped porch on round columns, quoins); no regression.
Justification: Az270 facade matches photo signature circular windows/porch; geometry would pass, identity-held status bars passage. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
