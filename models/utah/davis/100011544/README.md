---
nrhp_ref: 100011544
name: Miller, William H. and Helen, House
state: utah
county: davis
city: Farmington
address: 147 North 100 East
gers_id: 9b8e021d-2ee9-41b3-84b3-fa903d8aca5f
overture_version: 4
status: finished
held_reason: null
identity_held: false
lon: -111.8856737
lat: 40.98286661666667
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011544
  utah_shpo_nomination: https://ushpo.stage.utah.gov/wp-content/uploads/2025/01/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Wiliam-and-Helen-Miller-House_form.pdf
anchor:
  lon: -111.8856737
  lat: 40.98286661666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004d28e906aff85bc0d29d712bce7d4440e2e7bf07aff85bc0f11879b4cc7d4440a19fa9d7adf85bc05c59a2b3cc7d4440adc090d5adf85bc0a7881dd7d07d44401d8aa7c3aff85bc066c7a1d9d07d44407ca9e9c4aff85bc0675d482cce7d44404d28e906aff85bc0d29d712bce7d4440
  bbox:
  - -111.8857281
  - 40.9828095
  - -111.88561
  - 40.9829361
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011544 — Miller, William H. and Helen, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1868 1-story stone hall-parlor, vernacular Classical, random rubble, stone foundation, moderately pitched side-gable composite roof, shallow eaves/raking moldings, 2 brick chimneys at peak near N/S elevations. East facade center door with Classical surround/flat pediment/3-step stoop + small vertical 6/6 window N/S; rear west gable-roofed drop-siding addition full length + smaller lean-to; south 1 original window + carport awning on pipe posts. SHPO form + photos viewed (NPS undigitized).

## Match decision

Point-in-footprint score 90, 0.0 m, 120 m2; accepted. Chosen GERS 9b8e021d-2ee9-41b3-84b3-fa903d8aca5f, score 90.0, dist 0.0 m,
area 119.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.8856737, 40.98286661666667), never the NRHP
point [-111.88565899999998, 40.98289700000004]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.4 m, total 5.6 m. Eave 3.4/ridge 5.5 m, 1-story SHPO photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011544.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011544.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011544
- Utah SHPO nomination form: https://ushpo.stage.utah.gov/wp-content/uploads/2025/01/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Wiliam-and-Helen-Miller-House_form.pdf

- Overture 2026-12-16.0 footprint 9b8e021d-2ee9-41b3-84b3-fa903d8aca5f (embedded FOOTPRINTS + WKB in sculpt.py)

## Judge reviews

# Judge — 100011544 Miller, William H. and Helen, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: South carport awning on pipe posts and rear lean-to are weak; stone is flat taupe.
footprintProblem: none
Fix instructions: Strengthen carport/lean-to and Classical door surround/flat pediment; add stone variation; keep 2 chimneys and east hall-parlor facade.
Regression check: Windows regular symmetrical; no floating features; stoop not solid porch; silhouette correct; no overlaps.
