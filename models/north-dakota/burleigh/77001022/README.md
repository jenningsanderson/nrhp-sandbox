---
nrhp_ref: '77001022'
name: Northern Pacific Railway Depot
state: north-dakota
county: Burleigh
city: Bismarck
address: 410 E. Main Ave.
gers_id: 02d82595-580d-4991-b367-6ddd4598088b
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Portico/plaques/arch
  windows added, but oversize platform-merged footprint and squat twin towers remain.
lon: -100.7855656
lat: 46.8050233
eave_height_m: 7.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001022
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Portico/plaques/arch
    windows added, but oversize platform-merged footprint and squat twin towers remain.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -100.7855656
  lat: 46.8050233
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000087a2409f483259c08f05e0fa0b6747403ef83f764d3259c06bb933130c674740971293814d3259c0329985d107674740b570b43e403259c0447a408f0767474027b6cc33403259c0ca6548ba0b67474084503981443259c0e8da17d00b6747405ad18b7f443259c08385387b0c6747405e23939d483259c00b3b31900c67474087a2409f483259c08f05e0fa0b674740
  bbox:
  - -100.7859806
  - 46.8049182
  - -100.7851686
  - 46.8050709
publishable: false
---

# 77001022 — Northern Pacific Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

NP depot 3-part: 2-story central block 44x36ft, 1-story wings 51.5/61.5x33ft, twin 13ft-square towers flanking north facade (domes/cupolas removed 1954, peaked tile roofs, Tuscan campanile effect), terracotta Monad plaques, recessed entrance portico 6 concrete Tuscan columns, shaped gables, arch-system wing walls, marble-chip concrete walls, red tile roof originally. Photo viewed (facade north). Footprint includes shelters/platform; 3-part volume modelled within.

Chosen GERS `02d82595-580d-4991-b367-6ddd4598088b` v4, score 90.0, dist 0.0m,
area 923.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident point-in-footprint score 90; footprint oversize flagged.
Status: held pending judge. Held: footprint 924m2 vs ~480m2 building (shelters/platform merged); identity held.
Anchor = footprint ring vertex-mean (-100.7855656, 46.8050233), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.2m, total 12.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): arch-system wing windows, Monad plaque discs and the six-column entrance portico made legible; oversize platform footprint trap unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
