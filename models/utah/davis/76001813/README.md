---
nrhp_ref: 76001813
name: Bountiful Tabernacle
state: utah
county: davis
city: Bountiful
address: Main and Centre Sts.
gers_id: 9b80e740-8bcc-414d-a901-ec6bc69df57e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.87921983170733
lat: 40.88885856341463
eave_height_m: 7.2
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001813.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001813.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001813
anchor:
  lon: -111.87921983170733
  lat: 40.88885856341463
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002a000000b0462c184bf85bc06049a8cfc4714440b0462c184bf85bc0cba3761ac471444094ddcce847f85bc036e49f19c471444094ddcce847f85bc0ef65ec95c37144401d93c5fd47f85bc0ef65ec95c37144401d93c5fd47f85bc026f5aff6c1714440e7f230fe47f85bc09ee9ca0cc0714440c4d7327447f85bc09ee9ca0cc07144408e379e7447f85bc0a00fe03ebc714440593e816646f85bc00b50093ebc7144403c9e3b6645f85bc00b50093ebc714440713ed06545f85bc063ebbe08bf7144409191fd3d42f85bc0ce2be807bf7144405bf1683e42f85bc0110d41c4bc71444085178e3141f85bc0110d41c4bc71444044fd892540f85bc0110d41c4bc714440b03db32440f85bc0d3e2e71ac17144400328a14f3ff85bc0d3e2e71ac17144400328a14f3ff85bc06da1759ec271444039c8354f3ff85bc066683c11c47144406e68ca4e3ff85bc00bc91352c87144406e68ca4e3ff85bc0455156c2c9714440a4085f4e3ff85bc074fdcc6acb7144406244471740f85bc074fdcc6acb71444098e4db1640f85bc072a9a514cf7144400e9f742241f85bc007697c15cf714440baf9a12d42f85bc007697c15cf71444085590d2e42f85bc0fc36c478cd714440e283e85a45f85bc091f69a79cd714440e283e85a45f85bc03cd862b7cf714440f4eb3d4b46f85bc03cd862b7cf714440ac7e5b6647f85bc03cd862b7cf71444076dec66647f85bc0af29eb92cc714440ff34fff947f85bc044e9c193cc714440ff34fff947f85bc04565c39aca714440c9946afa47f85bc01cbe3be8c8714440c9946afa47f85bc0b726dd96c8714440e5e6c0174bf85bc04ce6b397c8714440e5e6c0174bf85bc0d5873fd4c7714440bc0853944bf85bc0d5873fd4c77144408668be944bf85bc06049a8cfc4714440b0462c184bf85bc06049a8cfc4714440
  bbox:
  - -111.8796131
  - 40.8885572
  - -111.8788639
  - 40.8891515
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001813 — Bountiful Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1851-63 chapel rectangle 40x80 ft, portico over front (west) entrance, small rear utility room, stone foundation, adobe walls plaster/stucco, single centered inset tower capped by five spires, shingled medium-pitch gable, boxed returned cornice, decorated frieze, each side wall 3 large 3-sash recessed windows with capstone lintels + basement windows, front 2 half-round ventilators, 2 entrance doors under portico following main gable line on 6 fluted wood columns, front stairs; 1925 north wing + 1957 rear wing integrated style. Photos p.1 viewed (front + tower/five spires). Merged complex trace: chapel+portico+tower at full scale in west/center, additions as lower masses, trace not filled as one mass.

## Match decision

Named candidate 'Bountiful Tabernacle' score 115, 0.0 m, 2681 m2 merged complex; accepted, documented chapel modelled within trace. Chosen GERS 9b80e740-8bcc-414d-a901-ec6bc69df57e, score 115.0, dist 0.0 m,
area 2680.6 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Bountiful Tabernacle.
Anchor = footprint ring vertex-mean (-111.87921983170733, 40.88885856341463), never the NRHP
point [-111.87927857699998, 40.88899149200006]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: ashlar wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 7.2 m, total 20.0 m. Chapel eave 7.2/ridge 11.0 m (40x80 ft plan), tower belfry 15.4, center spire 20.0 m, corner spires 17.4 m from photo.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001813.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001813.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001813


- Overture 2026-12-16.0 footprint 9b80e740-8bcc-414d-a901-ec6bc69df57e (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

subordinated additions (lower, shorter, pitched hip roofs, not flat slabs); enlarged chapel legibility: taller ridge, bigger portico, wider tower, larger center + four corner spires, larger 3-sash side windows, shingle roof contrast.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 76001813 Bountiful Tabernacle

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 2/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 2/3/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Huge flat black addition slabs dwarf the 40x80 ft chapel; portico, side 3-sash windows and tower/five spires are too small to read at complex scale.
footprintProblem: merged
Fix instructions: Model additions as lower pitched/integrated masses, enlarge chapel/portico/tower legibility within merged trace without filling it as one mass.
Regression check: Side windows regular but tiny; spires present not floating; flat addition roofs are regression; silhouette addition-dominated; overlaps at junctions.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: addition masses still dwarf the 40x80 ft chapel as large low hip slabs within the merged complex trace.
footprintProblem: merged
Regression check: tower/five spires and portico now legible, side windows larger, additions pitched not flat, no floating features.
Justification: Chapel legibility improved, but complex-scale massing still buries the historic chapel; HELD.
