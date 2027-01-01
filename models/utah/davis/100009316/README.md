---
nrhp_ref: 100009316
name: Leonard–Taylor House
state: utah
county: davis
city: Farmington
address: 94 East 500 North
gers_id: 6832c9ef-e197-4fc1-bc1a-14f4dc72427d
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.8857051
lat: 40.98842403333333
eave_height_m: 3.7
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009316
anchor:
  lon: -111.8857051
  lat: 40.98842403333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000301812e6acf85bc0c7478b33867e444047938b31b0f85bc0e58e4825867e44408854072fb0f85bc0033862d2847e44407c5e961bb1f85bc01b7a30ce847e444028603b18b1f85bc0161f5503837e44401fdb32e0acf85bc0e195c915837e4440301812e6acf85bc0c7478b33867e4440
  bbox:
  - -111.8858098
  - 40.9883732
  - -111.8855515
  - 40.9884705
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

# 100009316 — Leonard–Taylor House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Leonard-Taylor House, 94 E 500 N, Farmington Settlement Era MPS, period 1863-1878, Classical+Victorian, originally double-cell, rare stone building, expansion for polygamous family, Boston ivy on stone, porch previously removed (white lines around front door), shed/garage non-contributing (Utah NR Review Committee minutes 2023-05-18). Nomination undigitized at NPS; Mapillary panorama (creator rking, CC BY-SA 4.0, local cache only) shows 1.5-story stone house, side-gable brown roof, long south elevation to street with door/windows. Fenestration rhythm inferred from that view + double-cell form; identity_held.

## Match decision

Point-in-footprint score 90, 0.0 m, 206 m2, 21.7x10.8 m; footprint certain, detail partly inferred, identity_held. Chosen GERS 6832c9ef-e197-4fc1-bc1a-14f4dc72427d, score 90.0, dist 0.0 m,
area 206.3 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.8857051, 40.98842403333333), never the NRHP
point [-111.88555999999994, 40.988432000000046]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.7 m, total 6.6 m. Eave 3.7/ridge 6.5 m from Mapillary view proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
Mapillary used (NPS undigitized): Mapillary panorama 2400625900443746 by rking, CC BY-SA 4.0 (local cache-ut11/mapillary only).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009316.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009316.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009316

- Mapillary panorama 2400625900443746 by rking, CC BY-SA 4.0 (local cache-ut11/mapillary only)
- Overture 2026-12-16.0 footprint 6832c9ef-e197-4fc1-bc1a-14f4dc72427d (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

differentiated/subordinated expansion mass with junction seam band, full-scale chimneys, darker roof vs stone. COULD NOT FIX: nomination undigitized and Mapillary not legible for fenestration/ivy/removed-porch evidence — needs nomination or legible dated imagery.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 100009316 Leonard-Taylor House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Nomination undigitized and Mapillary panoramas in cache do not legibly prove fenestration; long stone side-gable form is plausible but expansion/ivy/removed-porch evidence is not shown.
footprintProblem: none
Fix instructions: Obtain nomination or legible dated imagery; differentiate double-cell/expansion masses and document south fenestration before pass.
Regression check: Windows sparse; chimneys very small; no floating features; no porch (correctly removed); silhouette long/low; no overlaps.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: nomination undigitized and cached Mapillary does not legibly prove fenestration, ivy or removed-porch evidence.
footprintProblem: none
Regression check: expansion mass subordinated with seam, chimneys grounded, windows regular.
Justification: Long stone side-gable form is plausible and footprint certain, but detail remains inferred; HELD.
