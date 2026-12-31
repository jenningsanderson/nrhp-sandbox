---
nrhp_ref: '80004283'
name: Dickey County Courthouse
state: north-dakota
county: Dickey
city: Ellendale
address: Off U.S. 281
gers_id: 7e58f823-87c2-4ad8-b160-4f66d32ccb32
status: finished
held_reason: null
lon: -98.52375559999999
lat: 46.00402200952381
eave_height_m: 9.0
total_height_m: 20.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004283.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004283.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004283
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.52375559999999
  lat: 46.00402200952381
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000009323f83a84a158c04ff74bd58700474044dc9c4a86a158c0f6f301dc87004740a3fbde4b86a158c04407133587004740f6ab4a6c88a158c0ea03c93b8700474049aaa56f88a158c0aaec60698500474078cf81e588a158c0d46b0e6b850047402bed1eea88a158c0e1dd808582004740fcc7427488a158c0b75ed383820047408566327788a158c0eeed96e48000474032b6c65686a158c047f1e0dd80004740c7759d5786a158c0f40c2b268000474051a4fb3985a158c00c4ff9218000474016bdf84784a158c04d10751f80004740b69db64684a158c0a0f42ad78000474017afc3e281a158c0d078c7ce8000474058703fe081a158c02ea9da6e820047402f675b7281a158c0052a2d6d820047407c49be6d81a158c0f7b7ba5285004740dbf236db81a158c02137685485004740525447d881a158c0624ed02687004740f2423a3c84a158c09d0a5d2e870047409323f83a84a158c04ff74bd587004740
  bbox:
  - -98.5239816
  - 46.00391
  - -98.5235247
  - 46.0041461
publishable: true
---

# 80004283 — Dickey County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1910 Beuchner & Orth courthouse, dark brown brick, white limestone cornices/trim, symmetrical classical facade, central portico with fluted Corinthian columns and pediment, bracketed arched door hood, paired columns on tall dome tower, belvedere finial with belcast roof, dentiled pilasters between second-story windows. Photo viewed.

Chosen GERS `7e58f823-87c2-4ad8-b160-4f66d32ccb32` v2, score 115.0, dist 0.0m,
area 755.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in, name-sim 1.00 Dickey County Courthouse, score 115.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-98.52375559999999, 46.00402200952381), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.0m, total 20.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
