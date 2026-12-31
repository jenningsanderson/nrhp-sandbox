---
nrhp_ref: '07000016'
name: Union Storage & Transfer Cold Storage Warehouse and Armour Creamery Building
state: north-dakota
county: Cass
city: Fargo
address: 1026-1032 Northern Pacific Ave. and 1034-1102 Northern Pacific Ave.
gers_id: 3169790e-3911-4932-938e-d37f16293c1c
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Art Deco front/sign
  fixes barely legible; two plain slabs in merged 5225m2 footprint, footprint fit unchanged below bar.
lon: -96.79457448666668
lat: 46.876548559999996
eave_height_m: 15.0
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000016
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Art Deco front/sign
    fixes barely legible; two plain slabs in merged 5225m2 footprint, footprint fit unchanged below bar.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -96.79457448666668
  lat: 46.876548559999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000aecacf57da3258c0d97c5c1b2a7047407e5de1b8e73258c00e34fa2c2a7047407e5de1b8e73258c06ad95a5f24704740c921e2e6d43258c029bcba192470474004f57700d53258c0d16bfd3e2d7047408dd5e6ffd53258c09bb45f2d2d70474069723106d63258c09b8015962e7047404b427d26d63258c078fb62a538704740994121a7d43258c04244c593387047404688e1d9d43258c034e900d248704740a71831fddc3258c09f573cf548704740307205cadc3258c0fbfc9c27437047406b459be3dc3258c0fa6ea9392f704740f6903a4bda3258c065dde45c2f704740c0f0a54bda3258c0e87981a32e704740aecacf57da3258c0d97c5c1b2a704740
  bbox:
  - -96.7953932
  - 46.8761017
  - -96.7942293
  - 46.8772265
publishable: false
---

# 07000016 — Union Storage & Transfer Cold Storage Warehouse and Armour Creamery Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1930 Art Deco/International cream modular brick: 4-story cold-storage warehouse, 5-bay north front with recessed panels, engaged stepped pilasters, chevron brick bands, flat parapet; adjoining Armour Creamery with large sign; photos in nomination text viewed.

Chosen GERS `3169790e-3911-4932-938e-d37f16293c1c` v3, area 5224.7m2, sources ['OpenStreetMap'].
Identity: held: merged footprint (5225m2, both warehouse+creamery+later), nearest large footprint 35.8m, score 4.2; principal volumes modelled within footprint. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.79457448666668, 46.876548559999996), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 15.0m, total 16.2m. Front face: N.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.3: "Art Deco recessed panels, stepped pilasters, chevron bands and Armour sign absent; two plain slabs in merged footprint." Stage-5 fix in `sculpt.py` `refine()`: Art Deco stepped pilasters/panel frames/chevron bands on the 5-bay N front and a large Armour sign board with letter blocks on the creamery. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
