---
nrhp_ref: '83001940'
name: Wahpeton Hospital
state: north-dakota
county: Richland
city: Wahpeton
address: 720-722 Dakota Ave.
gers_id: 6efe9538-9cd0-4688-a0c4-9ecadf1c18fa
status: finished
held_reason: null
lon: -96.61088352
lat: 46.26424366
eave_height_m: 8.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001940
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.61088352
  lat: 46.26424366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000083328d26172758c042f1be85d0214740dc35d71f172758c039d4efc2d6214740b2231f05192758c0219221c7d621474047e3f505192758c0c8a87c19d6214740057b02171a2758c0f2272a1bd621474016b8e11c1a2758c0542e9e8bd0214740dbe7e73c192758c095ef1989d021474070a7be3d192758c07894efbecf214740d65b5e14182758c04e1542bdcf214740419c8713182758c06c706c87d021474083328d26172758c042f1be85d0214740
  bbox:
  - -96.6109688
  - 46.2641522
  - -96.6107864
  - 46.264367
publishable: true
---

# 83001940 — Wahpeton Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Wahpeton Hospital (1911), 720-722 Dakota Ave. Section 7 + Photos 1-3: two-story masonry, approx 50x100ft, raised brick basement, red-orange face brick, stone water table/sills, brick quoins, two belt courses, bell-cast deeply overhung hipped roof, continuous hip dormers east/west, projecting two-story front portico south under pedimented gable with columns/balustrades. Chosen footprint south portico protrusion matches; larger east footprint rejected. Assumptive nearest 8.8m.

Chosen GERS `6efe9538-9cd0-4688-a0c4-9ecadf1c18fa` v2, score 31.2, 8.8m from
NRHP point, 298.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive nearest 8.8m (score 31.2); south portico protrusion in footprint converges.
Anchor = footprint ring vertex-mean (-96.61088352, 46.26424366), never the NRHP point.
Status: held — assumptive nearest <=25m (8.8m, score 31.2<34); portico shape converges, identity flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.6m, total 11.6m. Eave 8.6m raised basement + 2 stories, hip ridge 11.6m; Overture height 6.27m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): windows darkened (near-white accent replaced with dark glazing), bell-cast deeply-overhung eave flare added, continuous hip dormers rebuilt as long east/west dormer volumes with regular window rows, brick quoins/belt courses/water-table band and portico columns/balustrades strengthened. Regular bay rhythm kept; assumptive-identity trap unchanged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
