---
nrhp_ref: 80000282
name: Congregational Church
state: new-hampshire
county: coos
city: Berlin
address: 921 Main St.
gers_id: b81a55ee-77b1-4168-9d11-3a1aae3d047a
overture_version: 2
status: finished
lon: -71.171190925
lat: 44.477757612
eave_height_m: 7.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000282
sculpt: sculpt.py
anchor:
  lon: -71.171190925
  lat: 44.477757612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005895d810f7ca51c086fa021f283d46403a7c2d43f7ca51c010feea16263d46406a1a6f86f6ca51c0e7502bf1253d46405e279aacf6ca51c0a695e766243d4640f3a4f1b0f5ca51c0596e6935243d46402917748cf5ca51c0f931e6ae253d46402a7c6c81f3ca51c0e165e146253d46404e0d349ff3ca51c0177fdb13243d4640f5543d4ff2ca51c0296096d1233d464007f1dcd6f1ca51c0b636e8a6283d4640fb1175d5f2ca51c0981d3dd9283d4640ef0797e9f2ca51c03f068607283d4640beabd4a2f4ca51c0b6dac35e283d4640c53d963ef4ca51c0661767672c3d4640b2fa7ec5f5ca51c0e3f093b42c3d4640e11f5b3bf6ca51c0e0cf3af4273d46405895d810f7ca51c086fa021f283d4640
  bbox:
  - -71.1713417
  - 44.4776556
  - -71.1710107
  - 44.4779268
publishable: true
held_reason: null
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
  sculptor_agent: 62cf5d5f-4370-4086-85ad-2a82b2210c73
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000282 — Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (finalize sets); awaiting independent judge. No judge scores claimed.
Identity: confident.

## Evidence (Section 7 read; Photos PDF viewed)

1882 Stick Style woodframe church, irregular/cross-gable plan, clapboard+shingle+stickwork, steep black asphalt nave roof with cupola, tall bell tower (peaked door hood on sawn brackets, trefoil, 2 tall pointed windows, open belfry with railings, steep pyramidal flared roof, brackets, cross), nave gable triple stained-glass window, 3-bay partially open porch with gothic arches/trefoil spandrels and enclosed gabled ends with gothic windows, circular memorial windows south/rear, north wing altered windows. Front southeast/side southwest photo viewed.

## Match decision

Top b81a55ee score58.9 dist2.5m area399.2 named 'Berlin Congregational Church', irregular outline = cross-gable+tower+wing. Confident.
Chosen GERS `b81a55ee-77b1-4168-9d11-3a1aae3d047a` v2, score 58.9, dist 2.5 m,
area 399.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.171190925, 44.477757612), never the NRHP point
(-71.17113795999995, 44.47785546600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 52°,
   28.6×31.7 m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/pinnacles as
   documented; lettering not modelled.

Heights eave 7.5 m / total 19.0 m from nomination form and
photo proportion (see sculpt.py docstring). Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000282 Congregational Church
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Porch arches/doors/windows are conflated on one plane and stickwork is only an eave band; separate porch bays and add stickwork/shingle texture.
footprintProblem: none

Named 'Berlin Congregational Church' irregular outline matches cross-gable+tower+wing plan.
Tall bell tower with open belfry, steep pyramidal roof, cross, cupola and steep black nave roof match photos well.
Triple gable window and tower pointed windows read, but porch gothic openings overlap door/end windows irregularly in render.
White clapboard is right; documented shingle/stickwork contrast and trefoil detail are largely absent.
