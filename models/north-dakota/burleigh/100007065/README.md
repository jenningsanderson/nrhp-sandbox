---
nrhp_ref: '100007065'
name: St. George's Episcopal Memorial Church
state: north-dakota
county: Burleigh
city: Bismarck
address: 601 North 4th St.
gers_id: 4687fb7b-c5b9-45be-aca2-8a95811d7155
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Gothic window rhythm
  densified, but square tower cap remains squat/hipped and judged on substitute sources only.
lon: -100.7856129
lat: 46.8108891
eave_height_m: 6.2
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007065
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Gothic window
    rhythm densified, but square tower cap remains squat/hipped and judged on substitute sources only.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 4
sculpt: sculpt.py
anchor:
  lon: -100.7856129
  lat: 46.8108891
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000009ace4e06473259c00a4d124bca674740828c800a473259c0cf4e0647c9674740a8fe4124433259c0fed2a23ec9674740c0401020433259c0850662d9cc674740b94f8e02443259c0850662d9cc674740b94f8e02443259c061fc34eecd6747406b4ab20e473259c0317898f6cd6747406b4ab20e473259c05682c5e1cc67474003cfbd874b3259c026fe28eacc67474003cfbd874b3259c0dac87553ca674740f27d71a94a3259c00a4d124bca674740f27d71a94a3259c0ab7823f3c8674740b7990af1483259c0dbfcbfeac8674740b7990af1483259c0dac87553ca6747409ace4e06473259c00a4d124bca674740
  bbox:
  - -100.78586
  - 46.810819
  - -100.785347
  - 46.810973
publishable: false
---

# 100007065 — St. George's Episcopal Memorial Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Gothic Revival memorial church 1949, NOT digitized at NPS; substitute SHPO/Wikipedia: pumice-concrete walls, steep-pitched roofs, single square tower, stained glass with WWII-salvaged English glass, patterned after Cass Gilbert St John the Divine Moorhead. Named footprint point-in, score 110.6.

Chosen GERS `4687fb7b-c5b9-45be-aca2-8a95811d7155` v2, score 110.6, dist 0.0m,
area 495.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident named footprint; not digitized substitute; held.
Status: held pending judge. Held: NPS not digitized; substitute-source model held pending judge.
Anchor = footprint ring vertex-mean (-100.7856129, 46.8108891), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.2m, total 13.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): square tower cap rebuilt taller/steeper with finial and corner buttresses; stained-glass Gothic rhythm doubled on both nave sides; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
