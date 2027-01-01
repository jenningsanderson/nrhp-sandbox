---
nrhp_ref: 100006718
name: Cheney, Leroy and Alice, House
state: utah
county: davis
city: Centerville
address: 676 North Main St.
gers_id: a5d9b0ae-843b-46aa-bf5b-13b200bfc7d9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.87859399999999
lat: 40.925007699999995
eave_height_m: 3.5
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006718.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006718.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006718
anchor:
  lon: -111.87859399999999
  lat: 40.925007699999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005849754b3cf85bc07da2fcee677644409a0af1483cf85bc0316d495865764440c5f1327939f85bc0d869ff5e657644408330b77b39f85bc0249fb2f5677644405849754b3cf85bc07da2fcee67764440
  bbox:
  - -111.8786801
  - 40.9249678
  - -111.8785079
  - 40.9250476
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

# 100006718 — Cheney, Leroy and Alice, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Cheney, Leroy and Alice, House, 676 N Main St, Centerville MPS, listed 2021-07-12. Nomination Text+Photos undigitized at NPS pdfhost and no SHPO form/secondary description found; no Mapillary panoramas within 250 m. Form is INFERENCE from footprint (14.5x8.8 m, long axis E-W to Main St) and Centerville MPS era: 1.5-story brick house, gable to street (east), east porch, regular sash rhythm. Labelled inference throughout; identity_held.

## Match decision

Point-in-footprint candidate score 90, 0.0 m, 126 m2; footprint identity certain, building form inferred (no nomination), identity_held. Chosen GERS a5d9b0ae-843b-46aa-bf5b-13b200bfc7d9, score 90.0, dist 0.0 m,
area 126.0 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87859399999999, 40.925007699999995), never the NRHP
point [-111.87859433999995, 40.92501384500008]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.5 m, total 6.1 m. INFERENCE heights eave 3.5/ridge 6.0 m for 1.5-story form.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006718.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006718.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006718


- Overture 2026-12-16.0 footprint a5d9b0ae-843b-46aa-bf5b-13b200bfc7d9 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

regression pass only (lower roof, open porch rails, roof/wall contrast). COULD NOT FIX largest discrepancy: no nomination text/photos in cache, form is inference — needs nomination/SHPO form or dated imagery before any pass.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 100006718 Cheney, Leroy and Alice, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Form is inference only: no nomination text/photos in cache, so gable-to-street brick house, porch and dormers are unproven.
footprintProblem: none
Fix instructions: Obtain nomination/SHPO form or dated street imagery before any pass; then rebuild openings/features to evidence.
Regression check: Windows regular inferred rhythm; no floating features; porch open; silhouette generic; no overlaps. Inference flagged.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: form is inference only: no nomination text/photos in cache to prove gable-to-street brick house, porch or dormers.
footprintProblem: none
Regression check: regular sash rhythm, open porch, no floating features; nothing to regress against evidence.
Justification: Footprint is certain but building form is unproven; inference-only stays HELD per instructions.
