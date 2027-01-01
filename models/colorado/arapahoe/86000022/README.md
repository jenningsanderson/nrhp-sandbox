---
nrhp_ref: 86000022
name: Gully Homestead
state: colorado
county: arapahoe
city: Aurora
address: 200 S. Chambers Rd.
gers_id: d33cf1d0-7056-4afd-95fe-33e3b194da9d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.80959015
lat: 39.712317033333335
eave_height_m: 3.1
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000022
sculpt: sculpt.py
anchor:
  lon: -104.80959015
  lat: 39.712317033333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000D000000DDFD3BECCF335AC0E36025D52DDB4340CBC05CE6CF335AC03B3025372FDB4340D1ABA690D0335AC0E22CDB3D2FDB434018891A96D0335AC05AD93EE42DDB434000E88B18D1335AC0429770E82DDB4340A7E4411FD1335AC0BAE7AF462CDB434036882018D1335AC0BAE7AF462CDB43405F07CE19D1335AC00D5CD4DD2BDB4340E3BD0FACCF335AC0C06268D02BDB4340849ECDAACF335AC0CCF67C282CDB434019479B99CF335AC0CCF67C282CDB4340724AE592CF335AC0FAA2F3D02DDB4340DDFD3BECCF335AC0E36025D52DDB4340
  bbox:
  - -104.8096388
  - 39.7122746
  - -104.8095443
  - 39.7123792
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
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

# 86000022 — Gully Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: full-width front porch slender columns, three brick chimneys, one-story rear gabled section, wood siding shingle gable, loft windows; stable not modelled.

## Match decision

score56 dist9m name margin38; 70m2.
Chosen GERS `d33cf1d0-7056-4afd-95fe-33e3b194da9d` v1, score 56.1, dist 8.9 m,
area 70 m², margin 38.2, sources OpenStreetMap, Overture height None, name 'Gully Homestead', evidence ['dist 8.9m', "name-sim 1.00 'Gully Homestead'"].
Anchor = footprint ring vertex-mean (-104.80959015, 39.712317033333335), never the NRHP point [-104.80944050699998, 39.71234065700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.0×11.4 m block (u at -1.4°, front +v), gable_u roof, 1 story.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.1 m / total 5.2 m — one-story+loft form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 86000022 Gully Homestead (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/3/3.5/4 = 3.40
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: full-width front porch with slender columns displaced to rear/side token; chimneys and gable massing match but porch hierarchy lost
footprintProblem: none
