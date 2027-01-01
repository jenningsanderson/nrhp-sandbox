---
nrhp_ref: 97001324
name: Young Men's Hall--Tingey House
state: utah
county: davis
city: Centerville
address: 85 South 300 East
gers_id: 2f6dc984-cfbf-4d1b-a55b-2b2ae2c3227a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.87316746
lat: 40.91649565
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001324
anchor:
  lon: -111.87316746
  lat: 40.91649565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003e079623e4f75bc0953435bf50754440fc451a26e4f75bc03e29eed34c75444081d48107e1f75bc0566bbccf4c754440ec14ab06e1f75bc03dc791184e7544405e013beddff75bc0a807bb174e75444034828debdff75bc0953435bf5075444033373a42e1f75bc05473b9c15075444069d7ce41e1f75bc06bf706ba51754440dfbf7971e2f75bc09576b4bb51754440aa1fe571e2f75bc0d7f5b0bc507544403e079623e4f75bc0953435bf50754440
  bbox:
  - -111.8733001
  - 40.9164066
  - -111.873042
  - 40.9165568
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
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

# 97001324 — Young Men's Hall--Tingey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Young Men's Hall c.1872 Classical one-story stone hall, originally rectangular gable roof, c.1920 residence conversion added high hip roof + full-length front porch concrete slab two square columns wide eaves, central front door white stucco frame, uncoursed fieldstone, squared quoins SW/NW, south wood lintels, inscription west wall, c.1930s frame novelty-sided rear/north addition. Photos PDF is a 150x90 placeholder PNG (not digitized); form from Section 7 text only, inference labelled.

## Match decision

Point-in-footprint score 90, 0.0 m, 283 m2; accepted (hall + frame addition in trace). Chosen GERS 2f6dc984-cfbf-4d1b-a55b-2b2ae2c3227a, score 90.0, dist 0.0 m,
area 282.9 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87316746, 40.91649565), never the NRHP
point [-111.87322940299998, 40.916422726000064]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.2 m, total 7.0 m. Eave 4.2/total 7.0 m from Section 7 stories + photo proportions; Overture height 4.862479209899902.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient; Photos PDF placeholder, text only).

## Stage 5 — judge fix round

Text-only evidence: high hip roof, full-length west porch on two square columns only with slab/rail, central door with white stucco frame panel, squared quoins, inscription panel on west wall, frame rear addition distinct in trim; windows cut sparse. No photo exists in cache (placeholder) - form remains text-inferred.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001324 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Point-in-footprint; photos not digitized (placeholder).

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Text-only evidence: high hip roof/full porch with square columns and west inscription not legible, windows over-dense
footprintProblem: merged
Fix instructions: Full-length porch on two square columns, central stucco-framed door, quoins, inscription panel, frame rear addition distinct; seek photo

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

Re-judge scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Full-length porch columns and west inscription illegible (porch is a roof slab); text-only evidence, no photo
footprintProblem: merged
Regression check: High hip/sparse windows/frame rear addition improved; porch/inscription features not achieved.
Justification: Stone hall + hip roof + rear addition plausible from Section 7 only; features below bar, merged trace. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
