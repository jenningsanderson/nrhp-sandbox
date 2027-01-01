---
nrhp_ref: 97001325
name: Taylor, John W., Janet (Nettie), and May Rich, House
state: utah
county: davis
city: Farmington
address: 49 East 500 North
gers_id: 3cf98795-50a3-4cfc-a3e5-a9271794b093
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.88659492
lat: 40.98846344
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001325
anchor:
  lon: -111.88659492
  lat: 40.98846344
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b0404f5ebff85bc0a36b706c877e444086d8aa6ebff85bc00a29e4ef837e4440ed7e15e0bbf85bc0e07b24ca837e444017e7b9cfbbf85bc079beb046877e4440b0404f5ebff85bc0a36b706c877e4440
  bbox:
  - -111.8866841
  - 40.9883969
  - -111.8864631
  - 40.9885078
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

# 97001325 — Taylor, John W., Janet (Nettie), and May Rich, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1901 two-story red brick foursquare faces south attached north to c.1878 one-story adobe stucco house low hip roof, full-width front porch hip roof four massive square brick piers, sidelights diamond muntins + leaded transom main door, first-floor fixed panes dentil trim, second-floor paired 1-over-1, concrete lintels/sills, large west chimney + two east chimneys, 1920s frame garage east + addition west. Photo p.1 viewed (south foursquare facade + porch piers).

## Match decision

REASSIGNED identity_held: NRHP point is ~1 km west of 49 E 500 North, candidates there rejected. Farmington grid (Leonard-Taylor 94 E 500 North at lat 40.98843) puts this 216 m2 wide footprint at 49-East frontage with E/W additions; accepted assumptively by address-grid/size convergence. Chosen GERS 3cf98795-50a3-4cfc-a3e5-a9271794b093, score None, dist None m,
area 215.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88659492, 40.98846344), never the NRHP
point [-111.89795832699997, 40.98865895800003]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 6.4 m, total 9.2 m. Eave 6.4/total 9.2 m from Section 7 stories + photo proportions; Overture height 4.775515556335449.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Separated attached one-story adobe north house (stucco trim, low hip, phase break) from two-story brick foursquare; four massive square brick porch piers with rail, paired upper windows, diamond sidelights + leaded transom, chimneys seated; identity remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001325 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held reassignment NOT proven: grid strong (49E500N anchor lat 40.98846 vs Leonard-Taylor 94E500N 40.98843; lon between Main and 100E as 49E requires; NRHP point ~1 km west wrong) but no independent tie to this specific 216 m2 footprint; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Attached one-story adobe north house absorbed into foursquare; massive square brick porch piers thin slabs
footprintProblem: unsure-match
Fix instructions: Prove identity; separate adobe stucco north house low hip, four massive brick piers, paired upper windows, diamond sidelights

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
Largest discrepancy: Attached adobe north house not distinct; four massive brick porch piers still thin; identity unproven
footprintProblem: unsure-match
Regression check: Paired upper windows/sidelights/chimneys improved; phase separation/piers not legible at any azimuth.
Justification: Red foursquare massing present; adobe phase, piers and identity keep it held. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
