---
nrhp_ref: '91001467'
name: Tofthagen Library Museum
state: north-dakota
county: Nelson
city: Lakota
address: 116 W. B Ave.
gers_id: 94e3c3a3-b7c1-42bd-b967-3acca2b5389f
status: finished
held_reason: null
lon: -98.3451006
lat: 48.0417616
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001467.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001467.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001467
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 4
  - 4
sculpt: sculpt.py
anchor:
  lon: -98.3451006
  lat: 48.0417616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005b327d65149658c091589c7b5905484029d082ab179658c00e60dbec59054840e2372adc179658c0f7e1c56757054840139a2496149658c07ada86f6560548405b327d65149658c091589c7b59054840
  bbox:
  - -98.3452063
  - 48.0417164
  - -98.3449949
  - 48.0418068
publishable: true
---

# 91001467 — Tofthagen Library Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1927 red brick Prairie School/classical library, flat/asphalt roof, concrete basement slightly exposed, soldier-course sill, bold corbeled dentil cornice, shallow projecting central entry bay, single door + transom, concrete tablet above, solid brick railings + four steps, four grouped 1-over-1 sash in each front wing with brick label molding, large arched east window with corbeled hood, west smoke stack/fireplace. Section 7 + Photos read/viewed 2026-12-30; front facade south, east arched window visible.

Chosen GERS `94e3c3a3-b7c1-42bd-b967-3acca2b5389f` v1, score 23.3, dist 16.7m,
area 128.6m2, sources ['OpenStreetMap']. Identity: certain by name/address convergence: Overture name 'Lakota City Library', 16.7m from NRHP point, 128.6m2; same GERS rejected for Episcopal Church (its GIS point is erroneous).
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-98.3451006, 48.0417616), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 5.1m. Eave 4.6m single-story library over exposed basement; parapet total 5.1m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
