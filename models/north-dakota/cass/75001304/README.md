---
nrhp_ref: '75001304'
name: Northern Pacific Railway Depot
state: north-dakota
county: Cass
city: Fargo
address: 701 Main Ave.
gers_id: 5a2af689-f8dd-46a3-840c-9adf2c0b34c8
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Central gable/oriels
  added yet depot still reads as long low platform pancake; arched openings tiny at footprint scale.
lon: -96.789485375
lat: 46.874754925
eave_height_m: 5.0
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001304
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Central gable/oriels
    added yet depot still reads as long low platform pancake; arched openings tiny at footprint scale.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.789485375
  lat: 46.874754925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f482f4b97f3258c0e5d022dbf96f47409a7cb3cd8d3258c00212a859fb6f47401756e01a8e3258c08217224cf66f4740f4f52114803258c03ccdb85ff46f4740f482f4b97f3258c0e5d022dbf96f4740
  bbox:
  - -96.7899234
  - 46.8746452
  - -96.7890458
  - 46.8748581
publishable: false
---

# 75001304 — Northern Pacific Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Cass Gilbert Northern Pacific depot: dark brown brick, compact form, heavily bracketed broad hipped/gabled roof originally red tile overhanging platform, articulated arched openings, oriel windows, chimneys; photo viewed.

Chosen GERS `5a2af689-f8dd-46a3-840c-9adf2c0b34c8` v4, area 1177.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in footprint, score 90. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-96.789485375, 46.874754925), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.0m, total 9.5m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.5: "Tall gabled Cass Gilbert depot massing collapsed into a very long low red-roof pancake; oriels, chimneys and arched openings absent." Stage-5 fix in `sculpt.py` `refine()`: tall central gabled depot volume with arched centre window, four oriel turrets with conical caps, bracketed eaves, extra chimneys, and a regular 9-arch S opening row. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
