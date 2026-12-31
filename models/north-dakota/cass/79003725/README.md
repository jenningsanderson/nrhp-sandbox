---
nrhp_ref: '79003725'
name: DeLendrecie's Department Store
state: north-dakota
county: Cass
city: Fargo
address: 620--624 Main St.
gers_id: d8745cb4-ddd8-4631-a8bf-87a4985b9c72
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Regular upper windows
  and brick read, but corner/centre pavilions, pressed-metal cornice and storefront level still not legible
  in render.
lon: -96.789255325
lat: 46.874175550000004
eave_height_m: 19.0
total_height_m: 20.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003725
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Regular upper
    windows and brick read, but corner/centre pavilions, pressed-metal cornice and storefront level still
    not legible in render.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 2.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -96.789255325
  lat: 46.874175550000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b8921d1b813258c0be99e2bbde6f47403513c259803258c0ffa556a9ea6f474051a4fb39853258c0cfd90242eb6f474062c735f4853258c06a53d048df6f4740b8921d1b813258c0be99e2bbde6f4740
  bbox:
  - -96.7894259
  - 46.8739848
  - -96.7890839
  - 46.874367
publishable: false
---

# 79003725 — DeLendrecie's Department Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

DeLendrecie department store: originally 3 then 5 stories, red brick with red sandstone trim, corner/center pavilions with higher parapets, paired round-arch windows with brick voussoirs/keystones, flat-arch 3rd/4th, arched 5th, pressed-metal cornice; photo viewed.

Chosen GERS `d8745cb4-ddd8-4631-a8bf-87a4985b9c72` v3, area 923.8m2, sources ['OpenStreetMap'].
Identity: certain: point-in named deLendrecies footprint, score 104.3. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-96.789255325, 46.874175550000004), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 19.0m, total 20.4m. Front face: N.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 3.4: "Corner/center pavilions, pressed-metal cornice and storefront level weak/absent despite regular upper windows." Stage-5 fix in `sculpt.py` `refine()`: full-height corner/centre N pavilions with caps, bracketed pressed-metal cornice band, and six storefront bays with sign band. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
