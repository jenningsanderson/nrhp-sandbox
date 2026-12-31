---
nrhp_ref: 100011532
name: Van Fleet, Elias and Lucy, House
state: utah
county: davis
city: Farmington
address: 93 East 300 North
gers_id: cf1076c4-9651-4e46-9ee8-7d61cf11bfe8
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.88574618333332
lat: 40.985614516666665
eave_height_m: 3.5
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011532.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011532.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011532
  utah_shpo_nomination: https://ushpo.stage.utah.gov/wp-content/uploads/2024/12/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Elias-and-Lucy-Van-Fleet-House_form.pdf
anchor:
  lon: -111.88574618333332
  lat: 40.985614516666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009a04148fb0f85bc062669fc7287e4440bd67c988b0f85bc07b246fca267e4440a72ecf39aef85bc0875c5fda267e444036e9b644aef85bc0bb63b14d2a7e4440c3972e69b1f85bc0082f0b372a7e4440dbd9fc64b1f85bc05029c0c1287e44409a04148fb0f85bc062669fc7287e4440
  bbox:
  - -111.8858283
  - 40.9855588
  - -111.8856339
  - 40.985666
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 100011532 — Van Fleet, Elias and Lucy, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1870 1-story mortared-stone random-rubble cross-wing, vernacular Classical, symmetrical fenestration, raking moldings/returning eaves, moderately pitched side-gable asphalt roof, 2 non-original brick chimneys. East original facade center door with transom + window N/S, thick wood lintels, large vertical 1/1 windows; south current facade heavy porch in L of wings with battered Craftsman columns, door + windows under porch, sealed second door; west wrap-around hipped addition (drop siding), saltbox/cat-slide west stone wing, lean-tos north. SHPO form, aerial, floor plan + photos viewed (NPS undigitized).

## Match decision

Point-in-footprint score 90, 0.0 m, 159 m2; accepted. Chosen GERS cf1076c4-9651-4e46-9ee8-7d61cf11bfe8, score 90.0, dist 0.0 m,
area 158.9 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88574618333332, 40.985614516666665), never the NRHP
point [-111.88567399999994, 40.98560100000003]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.5 m, total 5.9 m. Eave 3.5/ridge 5.8 m, 1-story SHPO photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011532.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011532.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011532
- Utah SHPO nomination form: https://ushpo.stage.utah.gov/wp-content/uploads/2024/12/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Elias-and-Lucy-Van-Fleet-House_form.pdf

- Overture 2026-12-16.0 footprint cf1076c4-9651-4e46-9ee8-7d61cf11bfe8 (embedded FOOTPRINTS + WKB in sculpt.py)

## Judge reviews

# Judge — 100011532 Van Fleet, Elias and Lucy, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 4/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Stone reads flat taupe and dark roofs are bulky; west wrap addition/saltbox differentiation is weak.
footprintProblem: none
Fix instructions: Add stone variation, differentiate drop-siding wrap addition, keep heavy south porch with battered columns and east center-door facade.
Regression check: Windows regular; chimneys grounded; porch open; silhouette cross-wing correct; minor roof overlaps at L junction.
