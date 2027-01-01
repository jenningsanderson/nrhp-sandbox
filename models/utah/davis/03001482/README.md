---
nrhp_ref: 03001482
name: Porter, Nathan T. and Anna, House
state: utah
county: davis
city: Centerville
address: 224 South 210 West
gers_id: adb613e0-ce04-4d82-808a-bb55590bc937
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.88277046666667
lat: 40.915054266666665
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001482
anchor:
  lon: -111.88277046666667
  lat: 40.915054266666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dd8e15a17df85bc0e4c578831e7544409ccd99a37df85bc09a498a7e2375444071fd608580f85bc0474b2f7b237544407d1e488380f85bc04f48217f1f754440a19ba2c87ff85bc0e407f87f1f754440d63b37c87ff85bc02687f4801e754440dd8e15a17df85bc0e4c578831e754440
  bbox:
  - -111.8828443
  - 40.9149934
  - -111.8826678
  - 40.9151457
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001482 — Porter, Nathan T. and Anna, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1915 1.5-story Arts & Crafts bungalow facing east: orange/dark-purple glazed brick, wood-shingle gable ends/dormers, ridge parallel to front, deep full-width front porch on brick piers, symmetrical facade with large divided windows flanking glass door, large dormer above porch (gabled center casements + shed extensions), exposed rafter tails/knee brackets, brick chimney each end, dining/inglenook bays N/S, rear center bay + shed dormer. Photos p.1 viewed (east front).

## Match decision

Nearest candidate, score 26.4, 13.6 m, 236 m2, margin over 2nd (12.8); east-facing rectangular trace 14.8x16.8 m converges with documented plan/facade. Below 34 threshold, so identity_held. Chosen GERS adb613e0-ce04-4d82-808a-bb55590bc937, score 26.4, dist 13.6 m,
area 236.0 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88277046666667, 40.915054266666665), never the NRHP
point [-111.88283299699998, 40.915268610000055]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.4 m, total 6.4 m. Eave 3.4/ridge 6.2 m from photo proportions vs 16.8 m facade; chimneys 7.0 m.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001482.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001482.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001482


- Overture 2026-12-16.0 footprint adb613e0-ce04-4d82-808a-bb55590bc937 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

lowered/re-pitched roof to gable-parallel form (ridge 5.7 m, tighter overhang), rebuilt east dormer as gabled center casements with flanking shed-like extensions above the porch, regularized side windows, slimmer chimneys, darker shingle roof. Identity remains held (score 26.4) — could not fix in sculpt.py; FOOTPRINTS unchanged.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 03001482 Porter, Nathan T. and Anna, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven (score 26.4, below threshold) and roof reads as over-massive hip-like slab rather than documented gable ridge parallel to east front with large central dormer.
footprintProblem: unsure-match
Fix instructions: Verify identity/address convergence first; then lower/re-pitch roof to gable-parallel form, rebuild dormer as gabled center casements with shed extensions, regularize facade windows.
Regression check: Windows irregular in size on side elevations; no floating features; porch open on piers (not solid); silhouette roof-heavy; no overlaps seen.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity unproven (score 26.4) and roof still reads as a massive hip-like slab over the east porch rather than the documented gable ridge parallel to the front with large central dormer.
footprintProblem: unsure-match
Regression check: windows mostly regular; dormer casements small/triangular in render, no floating features, porch open.
Justification: Stage 5 lowered roof and rebuilt dormer, but identity-held status is unchanged in cache and massing remains roof-dominated versus the east-elevation photo.
