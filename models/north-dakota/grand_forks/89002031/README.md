---
nrhp_ref: '89002031'
name: Great Northern Freight Warehouse and Depot
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 899 Second Ave. N.
gers_id: 19bae541-b7e7-4c0e-97bc-3189888faaf2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted; Red-brown palette
  contradicts documented yellow common brick (Photos not digitized, judged vs text).
lon: -97.03798825
lat: 47.92082265
eave_height_m: 6.0
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002031
quality:
  verdict: HELD
  score: 3.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted; Red-brown palette
    contradicts documented yellow common brick (Photos not digitized, judged vs text).
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3
  - 2.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.03798825
  lat: 47.92082265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c06f8d19724258c09e85f35fd6f54740b370a312684258c09400906edff547402f41fcb26a4258c0e4a48ba8e4f547403b40e6b9744258c0ef29ef99dbf54740c06f8d19724258c09e85f35fd6f54740
  bbox:
  - -97.0383744
  - 47.9206047
  - -97.0376021
  - 47.9210406
publishable: false
---

# 89002031 — Great Northern Freight Warehouse and Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Great Northern Freight Warehouse and Depot brick stone/concrete foundation asphalt roof, long warehouse/depot rehabilitated apartments; text read, Photos PDF near-empty substitute text.

Chosen GERS `19bae541-b7e7-4c0e-97bc-3189888faaf2` v2, area 1179.1m2, score 90.0, dist 0.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.03798825, 47.92082265), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.0m, total 8.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.2: "Long low warehouse/depot mass reads (Photos PDF not digitized, judged vs text); openings tiny/sparse and depot detail absent." Stage-5 fix in `sculpt.py` `refine()`: fourteen-bay depot rhythm of larger rectangular windows alternating with loading doors, raised platform, sign band, eaves band and roof dormers (Photos PDF not digitized; text evidence only, accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
