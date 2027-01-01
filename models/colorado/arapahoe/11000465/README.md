---
nrhp_ref: 11000465
name: Englewood Post Office
state: colorado
county: arapahoe
city: Englewood
address: 3332 S. Broadway
gers_id: 22d41ccc-384c-486e-bf35-13bf7f832a5f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.98719539999999
lat: 39.656188029999996
eave_height_m: 5.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000465
sculpt: sculpt.py
anchor:
  lon: -104.98719539999999
  lat: 39.656188029999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000B000000A1B6B2E92D3F5AC09A34571701D4434099188167313F5AC04736FC1301D44340107A9164313F5AC0CDA2C1B7FAD343408386FE092E3F5AC0B560F3BBFAD343404EE6690A2E3F5AC0B55ABB48FCD34340727ACD612D3F5AC0491A9249FCD34340073AA4622D3F5AC0668929ECFDD343401F23EA4F2C3F5AC09008D7EDFDD34340B4E2C0502C3F5AC0C51561D4FFD343400CF7DBE82D3F5AC006D7DCD1FFD34340A1B6B2E92D3F5AC09A34571701D44340
  bbox:
  - -104.9873904
  - 39.6560888
  - -104.9870796
  - 39.6562833
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000465 — Englewood Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF placeholder (text-only): 1937 one-story flat-roof red brick post office 62x68ft main volume raised above grade full basement, gray limestone water table, simple decorative details, faces west Broadway, secondary service volumes east.

## Match decision

score90 point-in margin72; 459m2 vs documented main 392m2 incl service volumes.
Chosen GERS `22d41ccc-384c-486e-bf35-13bf7f832a5f` v1, score 90.0, dist 0.0 m,
area 459 m², margin 72.1, sources OpenStreetMap, USGS Lidar, Overture height 6.7, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-104.98719539999999, 39.656188029999996), never the NRHP point [-104.98724891599994, 39.656181606000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.5×26.6 m block (u at -89.8°, front +v), flat roof, 1 story.
2. Openings/features: 5 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 5.4 m / total 5.9 m — Overture 6.7m incl raised basement/parapet; eave 5.4 total 5.9.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 11000465 Englewood Post Office (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/2.5/3.5/3.5 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: flat-roof brick massing matches text but raised basement, limestone water table and west entrance hierarchy weak; windows sparse
footprintProblem: none
