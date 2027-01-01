---
nrhp_ref: 78002656
name: Farmer's Union Building
state: utah
county: davis
city: Layton
address: State and W. Gentile Sts.
gers_id: d1187db1-e2cc-4e1d-aacc-4f924c106fd2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.96601495
lat: 41.06068915
eave_height_m: 7.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002656.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002656.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002656
anchor:
  lon: -111.96601495
  lat: 41.06068915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f53f0ae8cffd5bc0dd50e740c587444048c5ff1dd1fd5bc0286cf58bc88744404599b278d6fd5bc0fb271312c4874440f213bd42d5fd5bc0af0c05c7c0874440f53f0ae8cffd5bc0dd50e740c5874440
  bbox:
  - -111.9662153
  - 41.0605706
  - -111.9658146
  - 41.0608077
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002656 — Farmer's Union Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1890+additions+1930 2-story white painted brick, roughly square plan, stone foundation, flat-ish roof (present appearance: cornice/pinnacles/pent corner/pediment removed 1930, modelled present); two front elevations east+north: east pairs of 1/1 windows in segmentally arched bays with pilasters/Corinthian mullions/foliated scroll panels, north similar smaller square bays, ground floor new fenestration. Photos p.1 viewed (NE corner). Frame rotated 29 deg to trace; local south side = east front, local east end = north front. Flat roof with parapet.

## Match decision

Top named candidate 'Aloha Golf' (126 m2) rejected by name/size; two large overlapping traces NW are halves of same building, larger chosen (398 m2, score 8.5, 31.5 m) by square-plan/size convergence with documented block at Gentile/State. Identity_held. Chosen GERS d1187db1-e2cc-4e1d-aacc-4f924c106fd2, score 8.5, dist 31.5 m,
area 398.4 m2, sources ['OpenStreetMap'], name None.
Anchor = footprint ring vertex-mean (-111.96601495, 41.06068915), never the NRHP
point [-111.96569835599996, 41.06044694000008]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 7.6 m, total 8.0 m. Parapet 7.6 m, 2-story photo proportions; flat roof.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002656.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002656.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002656


- Overture 2026-12-16.0 footprint d1187db1-e2cc-4e1d-aacc-4f924c106fd2 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

flat roof now thin slab inset behind raised parapet with cornice band (no pitched slab); ground floor rebuilt as wide storefront glazing distinct from upper paired arched bays. Overlapping-trace identity remains held.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 78002656 Farmer's Union Building

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 2/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Roof is a pitched slab instead of flat-ish roof with parapet, ground-floor storefront fenestration is wrong, and overlapping-trace identity is unproven.
footprintProblem: unsure-match
Fix instructions: Resolve overlapping traces/identity; flatten roof behind parapet, restore east/north paired arched upper bays with pilasters and distinct ground floor.
Regression check: Upper windows regular paired; ground windows wrongly regular arched; flat-roof regression; silhouette pitched; no porch.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: overlapping-trace identity unproven (8.5, 31.5 m); parapet reads thin/wireframe and rear elevations are blank.
footprintProblem: unsure-match
Regression check: flat roof now inset behind parapet, ground-floor storefront distinct from upper paired arched bays, windows regular.
Justification: Major form correction (flat parapet roof, white brick, storefront) but identity-held remains.
