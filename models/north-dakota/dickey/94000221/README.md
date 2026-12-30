---
nrhp_ref: '94000221'
name: Carroll House Hotel
state: north-dakota
county: Dickey
city: Fullerton
address: 19 N. Monroe St.
gers_id: 5a5886dc-fb8a-4bf9-8e33-c9bd833ed5be
status: finished
held_reason: null
lon: -98.42748576666666
lat: 46.162197625
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000221
quality:
  verdict: PASS
  score: 3.8
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.42748576666666
  lat: 46.162197625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000042ddf6f35c9b58c0f5f411f8c314474095aaa3995d9b58c08ab4e8f8c31447405f0a0f9a5d9b58c0ba6ccf87c21447400c3d62f45c9b58c025adf886c2144740d69ccdf45c9b58c097b0917fc114474030babc395c9b58c097b0917fc1144740fa19283a5c9b58c06e799bedc014474055ca2198599b58c044faedebc0144740f6aadf96599b58c0e38920cec31447407e18213c5a9b58c0e38920cec3144740b4b8b53b5a9b58c012222a9ec4144740777d8bf35c9b58c0d160aea0c414474042ddf6f35c9b58c0f5f411f8c3144740
  bbox:
  - -98.427588
  - 46.1621375
  - -98.4273431
  - 46.1622506
publishable: true
---

# 94000221 — Carroll House Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1889 rectangular 2.5-story wood-frame hotel, fieldstone foundation, clapboard first story, wood shakes second story and mansard roof, Second Empire banding, five shallow hipped dormers with paired windows, wraparound porch east/south with arches/columns/rails clad in shakes, hipped porch roof with gable over each entrance, 1/1 windows. Photo viewed.

Chosen GERS `5a5886dc-fb8a-4bf9-8e33-c9bd833ed5be` v1, score 55.1, dist 5.2m,
area 198.5m2, sources ['OpenStreetMap']. Identity: certain: score 55.1, name-sim 0.81 Carroll House, dist 5.2m.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-98.42748576666666, 46.162197625), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.4m, total 10.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
