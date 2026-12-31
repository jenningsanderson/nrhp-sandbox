---
nrhp_ref: 100011545
name: Van Fleet, Elias and Mary Ann, House
state: utah
county: davis
city: Farmington
address: 463 North 100 East
gers_id: 8a55bafa-b248-4cbe-8277-47d78d3fb9aa
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.88566355
lat: 40.988947275
eave_height_m: 3.5
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011545
  utah_shpo_nomination: https://ushpo.stage.utah.gov/wp-content/uploads/2024/12/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Elias-and-Mary-Ann-Van-Fleet-House_form.pdf
anchor:
  lon: -111.88566355
  lat: 40.988947275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a7bba1dfadf85bc0c7021544937e444000a8e2c6adf85bc0f4fe3f4e987e44408885b58caff85bc053358b61987e44402f9974a5aff85bc0bbf83658937e4440a7bba1dfadf85bc0c7021544937e4440
  bbox:
  - -111.8857206
  - 40.9888692
  - -111.8856065
  - 40.9890253
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011545 — Van Fleet, Elias and Mary Ann, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Pre-1868 1-story irregular/L-plan, Classical+Victorian, original hall-parlor + 2 rear additions (cross-wing ell west, second north of it, smooth brick arched windows pre-1896 + mid-20th c.), mortared stone/plaster/brick walls, moderately pitched side-gable asphalt roof, shallow eaves/raking moldings, 1 brick chimney center northern addition. East facade center deeply recessed door + transom, thick wood lintel, 6/6 window each side; north 1 center window + blank brick addition; south 2 windows. SHPO form + photos viewed (NPS undigitized).

## Match decision

Point-in-footprint score 90, 0.0 m, 155 m2; accepted. Chosen GERS 8a55bafa-b248-4cbe-8277-47d78d3fb9aa, score 90.0, dist 0.0 m,
area 154.6 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88566355, 40.988947275), never the NRHP
point [-111.88564099999996, 40.98896400000007]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.5 m, total 5.8 m. Eave 3.5/ridge 5.7 m, 1-story SHPO photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011545.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011545.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011545
- Utah SHPO nomination form: https://ushpo.stage.utah.gov/wp-content/uploads/2024/12/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Elias-and-Mary-Ann-Van-Fleet-House_form.pdf

- Overture 2026-12-16.0 footprint 8a55bafa-b248-4cbe-8277-47d78d3fb9aa (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

lowered roof pitch on all masses; differentiated brick additions (brown coursing bands, arched windows kept) from stone original; deep trim surround at recessed east door with taller flanking 6/6 windows.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 100011545 Van Fleet, Elias and Mary Ann, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Roofs are over-steep brown masses and stone/plaster/brick additions are undifferentiated, obscuring hall-parlor + rear additions sequence.
footprintProblem: none
Fix instructions: Lower roof pitch, differentiate stone original vs brick arched-window additions, sharpen deeply recessed east door with flanking 6/6 windows.
Regression check: Windows somewhat irregular; no floating features; no solid porch; silhouette roof-heavy; L-mass overlaps.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: roofs remain steep brown masses and stone/plaster/brick additions are barely differentiated, obscuring the hall-parlor + rear-additions sequence.
footprintProblem: none
Regression check: arched addition windows present, recessed east door surround improved, windows regular.
Justification: Pitch/material tweaks are marginal in render; massing still roof-dominated.
