---
nrhp_ref: '79003727'
name: Lisbon Opera House
state: north-dakota
county: Ransom
city: Lisbon
address: 413 Main Ave.
gers_id: cf8151dd-fe88-4dbb-b482-f3a6fce773bd
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; 3-1-3 grouping still
  not clearly legible and ghost sign is only an inset field; long-wall windows sparse vs photo.
lon: -97.6810476333
lat: 46.4423568
eave_height_m: 11.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003727
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; 3-1-3 grouping
    still not clearly legible and ghost sign is only an inset field; long-wall windows sparse vs photo.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.6810476333
  lat: 46.4423568
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a3cd716e936b58c0a2b37169a1384740221b48179b6b58c0fbb6bb62a13847402e3c2f159b6b58c0fdf675e09c384740ba652c3f956b58c07a747ee59c384740afee586c936b58c0a4f32be79c384740a3cd716e936b58c0a2b37169a1384740
  bbox:
  - -97.681341
  - 46.4422875
  - -97.680873
  - 46.4424259
publishable: false
---

# 79003727 — Lisbon Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Three-story bearing-wall brick opera house, basement, fieldstone foundation, flat tin roof between stepped low parapet lateral walls, brick corbeling and window arches; facade 3-1-3 fenestration all stories, 1/1 sash upper, altered tile storefront with plate glass; stage at far east end, horseshoe balcony. Section 7 + Photos read/viewed 2026-12-30; ghost sign on long north wall.

Chosen GERS `cf8151dd-fe88-4dbb-b482-f3a6fce773bd` v2, score 37.0, dist 3.0m,
area 549.2m2, sources ['OpenStreetMap']. Identity: score 37.0 >=34, 3.0m from NRHP point, 549.2m2; long block between one-story commercial neighbors as described.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.6810476333, 46.4423568), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.0m, total 11.8m. Eave 11.0m three stories from photos; stepped parapet total 11.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Group piers articulating the 3-1-3 facade, corbel brackets on three elevations, regular arched fenestration added to the near-blank south long wall and west facade, tile storefront band with plate-glass dividers, ghost-sign field inset, fieldstone foundation band. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
