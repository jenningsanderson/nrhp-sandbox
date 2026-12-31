---
nrhp_ref: '00001642'
name: German Evangelical St. Johns Church--Deutsche Evangelische St. Johannes Kirche
state: north-dakota
county: Morton
city: Hebron
address: 624 Church Ave.
gers_id: cdc815b7-8a3c-4776-a527-6b50b42d9f19
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Merged church+hall
  footprint caps fit below bar; hall still competes with nave despite lowering.
lon: -102.0468346467
lat: 46.9036998867
eave_height_m: 7.0
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001642.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001642.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001642
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Merged church+hall
    footprint caps fit below bar; hall still competes with nave despite lowering.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -102.0468346467
  lat: 46.9036998867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000002b12b81afe8259c0d5720c6da573474078da75cafe8259c018a5958cad734740c7ce801ffa8259c053477d48ae73474074435376fa8259c05d876a4ab2734740cbd53494ff8259c0586e0e7cb173474012b3a899ff8259c0874ecfbbb17347406b82a8fb008359c028ea7184b1734740b84d02e5008359c0b22fd978b07347405e190a8e018359c05fc1ec54af734740d030105f018359c07e569929ad734740f939f4cc018359c0dd5ed218ad7347400bbf8a42018359c04051d9b0a67347408959d4ccff8259c0f2b391eba67347402a0c80a7ff8259c0cf11f92ea57347402b12b81afe8259c0d5720c6da5734740
  bbox:
  - -102.0469849
  - 46.9034785
  - -102.0465163
  - 46.9038785
publishable: false
---

# 00001642 — German Evangelical St. Johns Church--Deutsche Evangelische St. Johannes Kirche

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Gothic Revival light-brown Hebron brick church, lancet/decorated windows, three-step buttresses with dark stone shoulder capping, ashlar sandstone foundation, corbelled dripline below steeply pitched roof eaves, tall central bell tower with spire over entrance. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `cdc815b7-8a3c-4776-a527-6b50b42d9f19` v1, score 37.0, dist 3.0m,
area 804.8m2, sources ['OpenStreetMap']. Identity: score 37.0 >=34, 3.0m from point, but 804.8m2 footprint merges church with adjacent hall/school mass; held merged, church nave/tower placed in west portion, remainder as low hall.
Status: held pending judge. Held: merged footprint 804.8m2 (church + hall/school mass); church principal modelled within, hall mass low.
Anchor = footprint ring vertex-mean (-102.0468346467, 46.9036998867), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 24.0m. Nave eave 7.0m ridge 12.0m; tower spire total 24.0m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Hall lowered (5.0/7.6m to 4.2/6.3m) so the church dominates the merged footprint; three-step buttresses with dark shoulder capping, taller/wider Gothic lancets both nave sides, corbelled dripline band + brackets, ashlar foundation. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
