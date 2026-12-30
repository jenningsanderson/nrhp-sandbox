---
nrhp_ref: '79003724'
name: Valley City Carnegie Library
state: north-dakota
county: Barnes
city: Valley City
address: 413 Central Ave.
gers_id: cfcf438a-9b0c-4dbd-817f-79f37d0bd092
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Four pressed-metal
  gable pediments and cupola still small in silhouette; intersecting roof planes read as muddled hip slabs
  rather than four gables.
lon: -98.0026775
lat: 46.926542625
eave_height_m: 6.8
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003724.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003724.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003724
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Four pressed-metal
    gable pediments and cupola still small in silhouette; intersecting roof planes read as muddled hip
    slabs rather than four gables.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -98.0026775
  lat: 46.926542625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000077be9f1a2f8058c0b3fb445497764740faa2f3d02d8058c08377a85c97764740a7a498cd2d8058c018f5ff6096764740ccf918622b8058c0b9ecc67196764740ea57df652b8058c0246f6f6d97764740de228b8f2a8058c0a1ec777297764740c1c4c48b2a8058c0cb29a67796764740d4dc651a288058c0d76196879676474068b3452d288058c0aa8889bc9b764740559ba49e2a8058c00a91c2ab9b764740a37d079a2a8058c0283adc589a764740aeb25b702b8058c016fdfc529a7647402b3064752b8058c0f853e3a59b7647403c7b78e02d8058c0575c1c959b764740895ddbdb2d8058c0760536429a7647403b191c252f8058c0a589d2399a76474077be9f1a2f8058c0b3fb445497764740
  bbox:
  - -98.0028775
  - 46.9264642
  - -98.0024477
  - 46.9266277
publishable: false
---

# 79003724 — Valley City Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Valley City Carnegie Library, 413 Central Ave. Section 7 + Photos (interior): Classical Revival brick, front portico white moulded-metal pediment/boxed bracketed cornice on four pink sandstone columns, fanlight over main entrance, radiating brick arch/pilasters, three 1/1 windows flanking entrance, plain windows on north/south wings, all roof gables pressed-metal pediment/cornice with laurel oval window/antefix, small metal cupola unifying four gables, raised basement. Nearest footprint huge merged block rejected; Overture-named Valley City Barnes County Public Library footprint 46.7m east chosen, cross-plan outline matches.

Chosen GERS `cfcf438a-9b0c-4dbd-817f-79f37d0bd092` v2, score 18.4, 46.7m from
NRHP point, 496.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassignment: merged block rejected; named library footprint 46.7m, cross plan converges.
Anchor = footprint ring vertex-mean (-98.0026775, 46.926542625), never the NRHP point.
Status: held — reassignment 46.7m from NRHP point; named footprint chosen, identity assumptive.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 10.5m. Eave 6.8m tall story + basement, gable/cupola 10.5m; Overture height 7.75m corroborates.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): four pressed-metal gable pediments made legible with laurel-oval disc windows and antefix finials at each gable apex, portico pediment/cornice enlarged with brackets and fanlight over the entrance, and the unifying cupola rebuilt larger with columned drum and finial; dark glazing replaces near-white accent. Cross plan and regular window rhythm kept; named-library reassignment trap unchanged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
