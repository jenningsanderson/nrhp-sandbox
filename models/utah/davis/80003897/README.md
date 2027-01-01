---
nrhp_ref: 80003897
name: Blood, Henry, House
state: utah
county: davis
city: Kaysville
address: 95 S. 300 West
gers_id: 540cea1a-3a28-489c-a2ac-81fd6e5b35b8
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.94374451666665
lat: 41.033527533333334
eave_height_m: 6.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003897
anchor:
  lon: -111.94374451666665
  lat: 41.033527533333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c00d8c1766fc5bc0cf09eb1049844440bb6af9dc64fc5bc0934d5e09498444402cb011d264fc5bc0f05d94ea4c844440003cfdfb67fc5bc05094dffd4c844440d1b7600468fc5bc0395e81e849844440cc2e731566fc5bc016e4c2dc49844440c00d8c1766fc5bc0cf09eb1049844440
  bbox:
  - -111.9438487
  - 41.0334789
  - -111.9436536
  - 41.0335996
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

# 80003897 — Blood, Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1896 William Allen 2-story Queen Anne brick/stone, square plan, multiple hipped roof, octagonal corner tower, side bays, hipped dormers, carved segmental window insets, turned porch elements; 1915 rear addition (kitchen/pantry/screen porch, bedrooms above), rear dormer facsimile, hipped kitchen porch Tuscan supports. Photos p.1 viewed (from SW, tower + porch). Tower modelled SW at full scale.

## Match decision

Top candidate score 39.4, 0.6 m, 186 m2; accepted. Chosen GERS 540cea1a-3a28-489c-a2ac-81fd6e5b35b8, score 39.4, dist 0.6 m,
area 185.6 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.94374451666665, 41.033527533333334), never the NRHP
point [-111.94377417599998, 41.03360405600006]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 6.6 m, total 11.0 m. Eave 6.6/hip 9.4 m, tower cone 11.0 m, photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003897.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003897.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003897


- Overture 2026-12-16.0 footprint 540cea1a-3a28-489c-a2ac-81fd6e5b35b8 (embedded FOOTPRINTS + WKB in sculpt.py)

## Judge reviews

# Judge — 80003897 Blood, Henry, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 4/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Octagonal tower windows are sparse/blank and carved segmental insets/turned porch detail are weak.
footprintProblem: none
Fix instructions: Add tower windows each floor, hipped dormers and porch detail; keep tower cone, side bays and rear addition.
Regression check: Windows regular; chimney/dormers grounded; porch open; silhouette tower correct; bay overlaps acceptable.
