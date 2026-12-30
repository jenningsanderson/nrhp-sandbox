---
nrhp_ref: '78001988'
name: Benson County Courthouse
state: north-dakota
county: Benson
city: Minnewaukan
address: B Ave.
gers_id: abfada78-acee-4812-b79d-fbad7ba49330
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Tower raised with
  parapet/cupola and dormers added, but massive north tower still merges into the main roof and side elevation
  is largely blank vs photos.
lon: -99.250366325
lat: 48.0689749
eave_height_m: 9.4
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001988
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Tower raised with
    parapet/cupola and dormers added, but massive north tower still merges into the main roof and side
    elevation is largely blank vs photos.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -99.250366325
  lat: 48.0689749
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c9224dbc03d058c0ad31e884d0084840750a4d6d04d058c0fc3f3d6cd8084840a27fdd4408d058c0038de3d1d70848402c38729307d058c0b37e8eeacf084840c9224dbc03d058c0ad31e884d0084840
  bbox:
  - -99.2505047
  - 48.0688451
  - -99.250228
  - 48.0691047
publishable: false
---

# 78001988 — Benson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

Two-story + attic + raised basement; battered stone foundation; brown brick; stone water table/sills/lintels/belt course; massive square north-facade tower with battlemented parapet, pyramidal roof, cupola; multi-hipped wood-shingle roof, hipped/gabled dormers, secondary cupolas, corbeled chimneys with stone caps; large arched north tower stair window; principal entrance at east end of north facade, one-story recessed porch, paired stone columns + brick piers. Photos: tower at east/right of north front, tall narrow windows, stone basement. Section 7 + Photos read/viewed. Footprint long axis runs N-S (tilted), north facade is the short end.

Chosen GERS `abfada78-acee-4812-b79d-fbad7ba49330` v2, score 37.5, dist 2.5m,
area 474.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: score 37.5, 2.5m, 474.7m2 vs nomination 90x60ft (c.501m2).
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-99.250366325, 48.0689749), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.4m, total 16.8m. Eave 9.4m (raised basement+2 stories+attic), tower/cupola total 16.8m from photos; Overture height 6.691m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs nomination Photos): north tower raised and completed — battlemented parapet on all four faces over a stone cornice, steep pyramidal roof, larger cupola (total 17.35m), secondary roof cupolas, two added dormers, larger arched tower stair window. Regression check: regular tall-window bays kept. Awaiting independent re-judge.
