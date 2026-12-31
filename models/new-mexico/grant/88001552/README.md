---
nrhp_ref: '88001552'
name: Bowden Hall
state: new-mexico
county: grant
city: Silver City
address: NE of Light Hall and SW of Heating Plant, WNMU
gers_id: 13e2c6eb-62bb-484f-9dff-082f4283b25b
overture_version: 3
status: finished
held_reason: null
lon: -108.28248239
lat: 32.77565864
eave_height_m: 7.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001552.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001552.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001552
sculpt: sculpt.py
anchor:
  lon: -108.28248239
  lat: 32.77565864
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004999791714125bc057e7bdd64a634040b903d08316125bc086f5903a4b6340400c303dab16125bc0e18e81864863404036c6f3be16125bc02fbc372b476340404fcc7a3114125bc0ee7085c14663404062122ee411125bc03be0ba6246634040bb1578dd11125bc05fe4afda46634040e54f0aa911125bc0921914724a6340404999791714125bc057e7bdd64a634040
  bbox:
  - -108.2826383
  - 32.7755855
  - -108.2823279
  - 32.7757333
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001552 — Bowden Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928 painted brick Mission Revival dormitory, hipped roof exposed rafters, gables east/west ends, front-center Mission arch with round louvered opening, 6/6 double-hung concrete sills, basement grilled windows, entrance brick pilasters raised brickwork single door sidelites/transom, rectangular 100x40ft. Photo south facade viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `13e2c6eb-62bb-484f-9dff-082f4283b25b` v3, score 61.5, dist 3.5 m,
area 378.4 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name Bowden Hall.
Exact name, nearest 3.5m score 61.5.
Anchor = footprint ring vertex-mean (-108.28248239, 32.77565864), never the NRHP point
(-108.28249877299999, 32.77575799600004).
Footprint problem: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted 29×13 m main block on footprint axes
   (u at 180°, front at +v), roof hip, plus documented wings where present.
2. Openings/features: 9 front bays, 4 side bays, 2 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 7.4 m / total 9.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.
