---
nrhp_ref: '77001032'
name: Ness, Andres O., House
state: north-dakota
county: Traill
city: Hatton
address: Oak Ave. and 6th St.
gers_id: 01263c5f-ef7e-43a5-919e-3d9ea1100769
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Large dormers on
  slopes now read, but wraparound porch renders partly solid, Ionic columns/balustrade weak and windows
  sparse.
lon: -97.4627604
lat: 47.637298
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001032
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Large dormers
    on slopes now read, but wraparound porch renders partly solid, Ionic columns/balustrade weak and windows
    sparse.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.4627604
  lat: 47.637298
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000938e72309b5d58c0a9e9697693d14740f1a77cbe9c5d58c0605f460c96d14740263f3d119f5d58c038a4518193d1474014a639c39e5d58c01aa54bff92d1474002ae75f39e5d58c0797f72ca92d1474044ceb1729e5d58c038aa89f491d1474056c675429e5d58c06e8f392a92d14740fdc5c7829d5d58c015ee4bec90d14740938e72309b5d58c0a9e9697693d14740
  bbox:
  - -97.4628337
  - 47.6372352
  - -97.462597
  - 47.6373916
publishable: false
---

# 77001032 — Ness, Andres O., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2.5-story concrete-block house 36x45ft incl porches, neutral walls, maroon quoins/water table/belt/sills, hipped roof with large gabled dormer each slope (stained glass, shingled pediment), wraparound porch NE+SE with Ionic columns, polygonal corner tower conical roof/finial, roof deck balustrade, paired chimneys. Carriage house/privy excluded (principal house only). Photo viewed (SE elev).

Chosen GERS `01263c5f-ef7e-43a5-919e-3d9ea1100769` v2, score 90.0, dist 0.0m,
area 158.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident: point-in-footprint, score 90; complex principal house only.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.4627604, 47.637298), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 10.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): large gabled dormers added on the remaining roof slopes, porch Ionic columns and the roof-deck balustrade made legible; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
