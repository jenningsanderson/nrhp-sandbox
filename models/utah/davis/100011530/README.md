---
nrhp_ref: 100011530
name: Chaffin, Henry and Leatha, House
state: utah
county: davis
city: Farmington
address: 189 North 100 East
gers_id: 4f1a4f3b-f2d8-49db-8fac-565c9ddce272
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.88576545000001
lat: 40.9834662
eave_height_m: 3.5
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011530
  utah_shpo_nomination: https://ushpo.stage.utah.gov/wp-content/uploads/2024/12/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Henry-and-Leatha-Chaffin-House_form.pdf
anchor:
  lon: -111.88576545000001
  lat: 40.9834662
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005ea10f96b1f85bc014cd0358e47d4440e13a10a3b1f85bc0cfa2772ae07d44404135142daff85bc099ebd918e07d4440be9b1320aff85bc0df156646e47d44405ea10f96b1f85bc014cd0358e47d4440
  bbox:
  - -111.8858421
  - 40.9834014
  - -111.8856888
  - 40.983531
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

# 100011530 — Chaffin, Henry and Leatha, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1881 1-story cross-wing, Victorian + vernacular Classical, brick (stone-veneer porch area post-2000), stone foundation, moderately pitched gable roof with broken cat-slide, raking moldings/deep eaves, no external chimneys. Long N-S wing + shorter cross-wing ell at north end; east primary facade recessed center porch on 2 tall battered wood columns, door with transom, 3 windows incl. large segmental-arch in ell; north symmetrical door + windows; south 3 windows. SHPO form + photos viewed (NPS undigitized).

## Match decision

Point-in-footprint score 90, 0.0 m, 178 m2; accepted. Chosen GERS 4f1a4f3b-f2d8-49db-8fac-565c9ddce272, score 90.0, dist 0.0 m,
area 178.0 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88576545000001, 40.9834662), never the NRHP
point [-111.88572599999998, 40.983464000000026]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.5 m, total 5.8 m. Eave 3.5/ridge 5.7 m, 1-story SHPO photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011530.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011530.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011530
- Utah SHPO nomination form: https://ushpo.stage.utah.gov/wp-content/uploads/2024/12/PRES-UT_Davis-County_Farmington-Settlement-Era-Buildings-MPS_Henry-and-Leatha-Chaffin-House_form.pdf

- Overture 2026-12-16.0 footprint 4f1a4f3b-f2d8-49db-8fac-565c9ddce272 (embedded FOOTPRINTS + WKB in sculpt.py)

## Judge reviews

# Judge — 100011530 Chaffin, Henry and Leatha, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 4/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Stone-veneer porch area and broken cat-slide roof are weak; roof slabs are bulky for a 1-story cross-wing.
footprintProblem: none
Fix instructions: Add stone veneer at porch, broken cat-slide profile and raking moldings; keep recessed porch on battered columns and segmental ell window.
Regression check: Windows regular; no floating features; porch open on columns; silhouette cross-wing correct; no overlaps.
