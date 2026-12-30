---
nrhp_ref: '89002304'
name: Watts Free Library
state: north-dakota
county: Cass
city: Leonard
address: 101 3rd St. N.
gers_id: e59cb694-e1c0-48e7-882d-a878941544be
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Green quoins/sign/Stick
  truss added but quoins protrude as over-complicated cubes; entry vestibule still weak.
lon: -97.24639397499999
lat: 46.6532732
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002304
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Green quoins/sign/Stick
    truss added but quoins protrude as over-complicated cubes; entry vestibule still weak.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.24639397499999
  lat: 46.6532732
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000c4b4dccc44f58c0b4f688e29f5347409542c5ddc54f58c0f09ea8119f53474012ac600ac54f58c0bc630c079d534740bf547df8c34f58c080bbecd79d5347400c4b4dccc44f58c0b4f688e29f534740
  bbox:
  - -97.2464518
  - 46.6532296
  - -97.2463361
  - 46.6533168
publishable: false
---

# 89002304 — Watts Free Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1911 Watts Free Library: 1-story concrete-block, white with green rock-faced quoins, hipped scalloped metal-shingle roof painted silver, deep scalloped-trim soffits, projecting entry vestibule with shallow gable, Stick truss and LIBRARY 1911 blocks, broad diamond-pane windows; photo viewed.

Chosen GERS `e59cb694-e1c0-48e7-882d-a878941544be` v1, area 45.3m2, sources ['OpenStreetMap'].
Identity: held: assumptive nearest footprint 10.7m, score 29.3 (below 34). Status: held pending judge.
Anchor = footprint ring vertex-mean (-97.24639397499999, 46.6532732), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.6m, total 5.9m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.8: "Green rock-faced quoins, Stick truss, LIBRARY 1911 blocks and scalloped soffits absent; entry vestibule triangular/weak." Stage-5 fix in `sculpt.py` `refine()`: green quoin blocks at all corners, Stick truss in the entry gable, LIBRARY 1911 sign blocks, scalloped soffit blocks, broad flanking windows and entry steps. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
