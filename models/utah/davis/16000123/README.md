---
nrhp_ref: 16000123
name: Smoot Dairy Farmhouse
state: utah
county: davis
city: Centerville
address: 1697 N. Main St.
gers_id: 2df946ce-9f4e-4641-8303-681be7ebe3d4
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.88053528999998
lat: 40.94194734
eave_height_m: 3.7
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000123
anchor:
  lon: -111.88053528999998
  lat: 40.94194734
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000029eb47059f85bc0c65e398c93784440efb6c13f5bf85bc08ba2ac84937844405af7ea3e5bf85bc0f62a8df392784440ad7f7cae5bf85bc0cdabdff192784440ef40f8ab5bf85bc074aecd6b9178444090dc9a745bf85bc0096ea46c91784440073eab715bf85bc02ec088c78f78444043a44ba459f85bc0697c15cf8f7844406d23f9a559f85bc051aad8f3907844401ae0826c59f85bc0e569aff490784440029eb47059f85bc0c65e398c93784440
  bbox:
  - -111.8805958
  - 40.9418878
  - -111.880458
  - 40.9420028
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000123 — Smoot Dairy Farmhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1936 1.5-story English Tudor Revival brick cottage 39x29 ft, T-shape projecting cross wing north, main gable parallel Main St + cross gable north half, steep gables, pressed-metal shingles rust-purple, multi-color fired brick, dark soldier stringcourses, tapered front chimney with star ties, round-head accents. East facade: north projecting wing (pair 6/1 + 9-light round-head upper), south porch, center round-head door+fanlight under small steep gable, 2 round-head windows flanking chimney; north/south 6/1 groups, south carport flat roof on battered stucco columns, west French door+deck. Photos in Text PDF viewed (east elevation).

## Match decision

Point-in-footprint score 90, 0.0 m, 130 m2, 11.6x12.7 m vs documented 11.9x8.8 m + cross wing/carport; accepted. Chosen GERS 2df946ce-9f4e-4641-8303-681be7ebe3d4, score 90.0, dist 0.0 m,
area 130.3 m2, sources ['OpenStreetMap'], name None.
Anchor = footprint ring vertex-mean (-111.88053528999998, 40.94194734), never the NRHP
point [-111.88046677599999, 40.94192762400007]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.7 m, total 7.0 m. Eave 3.7/ridge 6.9 m steep Tudor gables, photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000123.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000123.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000123


- Overture 2026-12-16.0 footprint 2df946ce-9f4e-4641-8303-681be7ebe3d4 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

separated palette: multi-color brick walls vs rust-purple pressed-metal roof; round-head door + fanlight disc, dark soldier stringcourse, tapered stacked front chimney, flat carport slab with fascia on battered two-stage columns.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 16000123 Smoot Dairy Farmhouse

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 4/3/3/2/4 = 3.20
Verdict: HELD
Largest discrepancy: Roof and walls are the same red-brown, losing multi-color brick vs rust-purple pressed-metal shingles; round-head door/windows and south carport are weak.
footprintProblem: none
Fix instructions: Separate wall/roof palette and texture, restore round-head accents/fanlight, tapered chimney detail and flat carport on battered columns.
Regression check: Windows regular; no floating features; porch/carport weak not solid; steep Tudor silhouette correct; no overlaps.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: round-head door/windows and fanlight remain weak at render scale.
footprintProblem: none
Regression check: rust-purple roof now separated from multi-color brick, tapered chimney, soldier course and flat carport on battered columns present, windows regular.
Justification: Palette separation plus carport/chimney/stringcourse fixes address the prior largest discrepancy; passes.
