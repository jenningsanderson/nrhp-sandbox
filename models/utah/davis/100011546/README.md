---
nrhp_ref: 100011546
name: Smith, Jesse Wells and Miriam, House
state: utah
county: davis
city: Farmington
address: 93 East 200 North
gers_id: 91840e88-939d-49b4-a8d8-99b753a34b9f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.885672975
lat: 40.98395265
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011546
anchor:
  lon: -111.885672975
  lat: 40.98395265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007d0ee2b9adf85bc079f71109f07d4440dd2d24bbadf85bc0a79d503ef37d44404db5bbacaef85bc012de793df37d4440e27492adaef85bc0a108f368f47d44404d817115b0f85bc00c491c68f47d44402302c413b0f85bc0d841caf4f07d44405f4ebffaaef85bc06d01a1f5f07d444095ee53faaef85bc0e4373b08f07d44407d0ee2b9adf85bc079f71109f07d4440
  bbox:
  - -111.8857473
  - 40.9838877
  - -111.8856034
  - 40.9840213
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011546 — Smith, Jesse Wells and Miriam, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Smith, Jesse Wells and Miriam, House, 93 E 200 N, Farmington Settlement Era MPS (1847-1896), listed Mar 2025. Nomination undigitized at NPS and no SHPO form found; Mapillary panorama (creator rking, CC BY-SA 4.0, local cache only) shows ivy-covered 2-story house behind trees with south porch and gable roof on corner lot. Modelled as stone 2-story cross-gable with south porch following MPS settlement-era form + that view; fenestration inferred. Identity_held.

## Match decision

Point-in-footprint score 90, 0.0 m, 141 m2 L-trace; footprint certain, form partly inferred, identity_held. Chosen GERS 91840e88-939d-49b4-a8d8-99b753a34b9f, score 90.0, dist 0.0 m,
area 141.3 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.885672975, 40.98395265), never the NRHP
point [-111.88561499999997, 40.98393800000008]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 5.4 m, total 8.0 m. Eave 5.4/ridge 7.9 m from Mapillary view proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
Mapillary used (NPS undigitized): Mapillary panorama 186148453392003 by rking, CC BY-SA 4.0 (local cache-ut11/mapillary only).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011546.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011546.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011546

- Mapillary panorama 186148453392003 by rking, CC BY-SA 4.0 (local cache-ut11/mapillary only)
- Overture 2026-12-16.0 footprint 91840e88-939d-49b4-a8d8-99b753a34b9f (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

regression pass only (lower roofs, rear elevations fenestrated in inferred rhythm, porch rails). COULD NOT FIX: nomination undigitized, form inferred from obscured Mapillary — needs nomination/SHPO form or legible imagery.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 100011546 Smith, Jesse Wells and Miriam, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Nomination undigitized; 2-story cross-gable stone form and fenestration are inferred from obscured Mapillary view, rear walls blank.
footprintProblem: none
Fix instructions: Obtain nomination/SHPO form or legible imagery; verify material, porch and fenestration before pass.
Regression check: Windows regular inferred; blank rear elevations; no floating features; south porch open; silhouette plausible but unproven.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: nomination undigitized; 2-story cross-gable stone form and fenestration are inferred from obscured Mapillary view.
footprintProblem: none
Regression check: rear elevations now fenestrated in inferred rhythm, porch rails present, no floating features.
Justification: Footprint certain, form unproven; inference-only stays HELD.
