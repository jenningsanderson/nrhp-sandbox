---
nrhp_ref: 100011518
name: Burns-Wood House
state: utah
county: davis
city: Farmington
address: 231 East 100 North
gers_id: 73d57ed6-3c76-4558-b9b4-02880e77dfa1
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.88266055
lat: 40.982327850000004
eave_height_m: 3.3
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011518
  utah_shpo_nomination: https://ushpo.stage.utah.gov/wp-content/uploads/2024/12/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Burns-Wood-House_form.pdf
anchor:
  lon: -111.88266055
  lat: 40.982327850000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000097e5eb327cf85bc06f23af18bf7d44402a0f1ce17ef85bc0e66db603bf7d44407ef66dd27ef85bc0c48fd6bdba7d4440eacc3d247cf85bc04d45cfd2ba7d444097e5eb327cf85bc06f23af18bf7d4440
  bbox:
  - -111.8827441
  - 40.9822614
  - -111.882577
  - 40.9823943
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

# 100011518 — Burns-Wood House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1861 1-story stone hall-parlor, vernacular Classical, symmetrical south facade (center door flanked equidistant 1/1 windows, thick wood lintels, semi-subterranean windows, low stoop, recent gable-front porch cover on 4x4 columns), mortared random-rubble stone + wide aluminum siding over adobe rear cross-wing (pre-1871) + 1950s east side addition with large horizontal window, west recessed lean-to porch on square columns partly infilled, moderately pitched asphalt roof, no chimneys. SHPO nomination form + photos viewed (NPS undigitized).

## Match decision

Point-in-footprint score 90, 0.0 m, 198 m2; accepted. Chosen GERS 73d57ed6-3c76-4558-b9b4-02880e77dfa1, score 90.0, dist 0.0 m,
area 198.3 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88266055, 40.982327850000004), never the NRHP
point [-111.88265099999995, 40.982297000000074]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.3 m, total 5.4 m. Eave 3.3/ridge 5.3 m, 1-story SHPO photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011518.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011518.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011518
- Utah SHPO nomination form: https://ushpo.stage.utah.gov/wp-content/uploads/2024/12/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Burns-Wood-House_form.pdf

- Overture 2026-12-16.0 footprint 73d57ed6-3c76-4558-b9b4-02880e77dfa1 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

reduced roof bulk; differentiated stone hall-parlor vs cream siding courses on adobe rear cross-wing vs east addition panel; sharpened symmetrical south facade with center door surround and taller flanking windows.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 100011518 Burns-Wood House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Roofs are over-large dark slabs and stone/adobe/siding additions are undifferentiated flat taupe; symmetrical south facade is weak.
footprintProblem: none
Fix instructions: Differentiate stone hall-parlor, adobe rear cross-wing siding and east addition; sharpen south center door/flanking windows and gable porch cover; reduce roof bulk.
Regression check: Windows sparse; no floating features; lean-to porch open; silhouette roof-heavy; mass overlaps at cross-wing.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: roofs remain over-large dark slabs and stone/adobe-siding/east-addition walls are still undifferentiated flat taupe.
footprintProblem: none
Regression check: south center door/flanking windows sharpened, porch cover present but tiny, windows regular, no floating features.
Justification: Facade symmetry improved, but roof bulk and material differentiation still below pass quality.
