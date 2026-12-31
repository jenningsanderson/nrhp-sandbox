---
nrhp_ref: '95001550'
name: Sunnyside Farm Barn
state: north-dakota
county: Morton
city: Mandan
address: Approximately 1.7 mi. W of Mandan, 0.5 mi. S of W. Main St. on S side of Dead Heart Slough
gers_id: 2a9e2bc4-6edb-499e-9855-64b2e397e410
status: finished
held_reason: null
lon: -100.9472954
lat: 46.820795
eave_height_m: 5.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001550.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001550.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001550
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -100.9472954
  lat: 46.820795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a10f96b1a13c59c0cc2901310969474014eb54f99e3c59c05bb6d61709694740c190d5ad9e3c59c0cf6740bd196947404eb51666a13c59c040db6ad619694740a10f96b1a13c59c0cc29013109694740
  bbox:
  - -100.947369
  - 46.82059
  - -100.947185
  - 46.821101
publishable: true
---

# 95001550 — Sunnyside Farm Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Two-story wood-frame dairy barn, concrete foundation, trussed gambrel roof, rectangular long narrow plan 36x180ft main axis north-south, horizontal drop siding with corner boards, overhanging eaves exposed rafter tails beadboard soffits, hay hood at each gable peak over hay-loft doors, five shed dormers evenly along each roof side, all exterior woodwork white. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `2a9e2bc4-6edb-499e-9855-64b2e397e410` v4, score 39.5, dist 0.5m,
area 715.6m2, sources ['Microsoft ML Buildings']. Identity: score 39.5 >=34, 0.5m from NRHP point, 715.6m2, 56.2x12.6m vs nomination 180x36ft.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.9472954, 46.820795), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.0m, total 10.6m. Eave 5.0m; gambrel ridge total 10.6m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
