---
nrhp_ref: '93001478'
name: Pence Automobile Company Warehouse
state: north-dakota
county: Cass
city: Fargo
address: 301 N. P Ave.
gers_id: f5179960-def9-409c-a2ea-8b5f4f165409
status: finished
held_reason: null
lon: -96.782776975
lat: 46.876187575
eave_height_m: 12.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001478.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001478.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001478
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -96.782776975
  lat: 46.876187575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000028aa6d791b3258c0fb850d052270474024fc4113173258c0fb850d0522704740ee5bad13173258c0bb97fbe4287047409647927b153258c0bb97fbe42870474060a7fd7b153258c07ddd335c2e7047409e95b4e21b3258c07ddd335c2e704740d43549e21b3258c071b66fa42270474004a3dcc71b3258c09578e51f2270474028aa6d791b3258c0fb850d0522704740
  bbox:
  - -96.782952
  - 46.8760382
  - -96.7825612
  - 46.8764148
publishable: true
---

# 93001478 — Pence Automobile Company Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1920 Pence Automobile warehouse: 3-story brick Classical Revival with terra-cotta trim, approx 75x140ft, regular bays of paired 6/6 windows, continuous stone sills/lintels, strong cornice/parapet, storefront/loading openings; photo viewed.

Chosen GERS `f5179960-def9-409c-a2ea-8b5f4f165409` v3, area 1073.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in footprint, score 90. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-96.782776975, 46.876187575), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.0m, total 13.2m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 3.3: "Strong cornice/parapet, terra-cotta trim and storefront/loading openings weak." Stage-5 fix in `sculpt.py` `refine()`: stacked cornice/parapet with brackets, terra-cotta floor bands and S piers, and large storefront/loading openings with sign band. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
