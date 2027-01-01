---
nrhp_ref: 94000306
name: Saddlehorn Caretaker's House and Garage
state: colorado
county: mesa
city: Grand Junction
address: Colorado National Monument
gers_id: d83e2c7e-5d7a-46c8-926a-e27a50d387cb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.7337444
lat: 39.101598575
eave_height_m: 3.3
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000306
sculpt: sculpt.py
anchor:
  lon: -108.7337444
  lat: 39.101598575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002AA7E26BF42E5BC0E150AEDF028D4340D540F339F72E5BC08839F70D028D4340992842EAF62E5BC04E41237DFF8C4340EE8E311CF42E5BC03B18B14F008D43402AA7E26BF42E5BC0E150AEDF028D4340
  bbox:
  - -108.7338395
  - 39.1015469
  - -108.7336493
  - 39.1016502
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000306 — Saddlehorn Caretaker's House and Garage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: NPS Rustic CCC native red sandstone caretaker residence one-story rectangular cedar shake gable entry gablet, stone chimney; garage separate footprint not modelled.

## Match decision

score56 dist9m name margin10 over garage candidate; residence 134m2 chosen, garage rejected as ancillary.
Chosen GERS `d83e2c7e-5d7a-46c8-926a-e27a50d387cb` v2, score 56.0, dist 9.0 m,
area 134 m², margin 9.7, sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.662355422973633, name "Saddlehorn Caretaker's House and Garage", evidence ['dist 9.0m', "name-sim 1.00 'Saddlehorn Caretaker's House and Garage'"].
Anchor = footprint ring vertex-mean (-108.7337444, 39.101598575), never the NRHP point [-108.73363545299998, 39.10149196900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.1×8.8 m block (u at 10.6°, front +v), gable_u roof, 1 story.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.3 m / total 5.8 m — Overture 3.66m ~eave/ridge mid; form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 94000306 Saddlehorn Caretaker's House and Garage (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/2.5/4/4 = 3.40
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: red sandstone gable residence and chimney match; entry gablet token/displaced and windows sparse
footprintProblem: none — garage separate, not modelled
