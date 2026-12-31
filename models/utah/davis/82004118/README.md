---
nrhp_ref: 82004118
name: Green, James, House
state: utah
county: davis
city: Bountiful
address: 206 N. 100 East
gers_id: 123788f7-305f-4ab5-bb19-bcfe38a28930
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.87807705
lat: 40.891649725
eave_height_m: 4.7
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004118
anchor:
  lon: -111.87807705
  lat: 40.891649725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d533cef030f85bc01e424b0d23724440eb3b1ae233f85bc0dc80cf0f237244404b5b5ce333f85bc0737a281b20724440345310f230f85bc01f7ccd1720724440d533cef030f85bc01e424b0d23724440
  bbox:
  - -111.878167
  - 40.8916044
  - -111.8779871
  - 40.891695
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

# 82004118 — Green, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1887-90 1.5-story simple brick box common bond, truncated hip roof (widow's-walk railing removed, modelled present), gable dormers east+west (facade dormer boxed cornice, pediment jig-sawn ornament, pilasters, 2 windows), west facade 3-part window stained-glass transom brick relieving arch + single long narrow door with transom/relieving arch, no porch (raised platform only), rear 1-story extension + frame dining bay. Photos p.1 viewed (west facade).

## Match decision

Point-in-footprint score 90, 0.0 m, 151 m2; accepted. Chosen GERS 123788f7-305f-4ab5-bb19-bcfe38a28930, score 90.0, dist 0.0 m,
area 150.8 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87807705, 40.891649725), never the NRHP
point [-111.87812620499994, 40.89161268700008]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 4.7 m, total 7.2 m. Eave 4.7/truncated hip 7.1 m, photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004118.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004118.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004118


- Overture 2026-12-16.0 footprint 123788f7-305f-4ab5-bb19-bcfe38a28930 (embedded FOOTPRINTS + WKB in sculpt.py)

## Judge reviews

# Judge — 82004118 Green, James, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Facade gable dormer is small and jig-sawn pediment/pilasters and stained-glass transom are weak.
footprintProblem: none
Fix instructions: Enlarge dormer to documented boxed-cornice form with 2 windows; keep truncated hip, arched west window/door and rear extension.
Regression check: Windows regular; no floating features; raised platform only, no solid porch; silhouette truncated hip correct; rear extension overlap minor.
