---
nrhp_ref: '86003740'
name: Holes, James, House
state: north-dakota
county: Cass
city: Fargo
address: 1230 Fifth St. N
gers_id: 4e067bba-7dfb-47af-b2ce-078655f373eb
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick, wide eaves,
  label lintels improved; veranda/brackets weak on far side, windows X forms.
lon: -96.78668069
lat: 46.89148852
eave_height_m: 7.5
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003740
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick, wide eaves,
    label lintels improved; veranda/brackets weak on far side, windows X forms.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -96.78668069
  lat: 46.89148852
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c79fa86c583258c0c7c672011e7247405c5f7f6d583258c0c031152c1f724740dd4bd0155b3258c06d33ba281f724740e96cb7135b3258c01051966b1b7247405b5947fa593258c0a5106d6c1b72474090f9dbf9593258c0bd6ce0b31a72474008a63fa0583258c0e6eb8db51a72474008a63fa0583258c08d30fb2b1a72474062539dc4563258c04c6f7f2e1a7247405732b6c6563258c0f14520031e724740c79fa86c583258c0c7c672011e724740
  bbox:
  - -96.7868094
  - 46.8914237
  - -96.7865459
  - 46.8915763
publishable: false
---

# 86003740 — Holes, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1879 James Holes House (Archives substitute): brick Italianate, two interlocking 2-story rectangles, one-story veranda across west and part south with square columns/scroll brackets, brick label lintels, wide bracketed eaves, low hipped roofs, two internal brick chimneys.

Chosen GERS `4e067bba-7dfb-47af-b2ce-078655f373eb` v2, area 276.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: held: NPS not digitized (National Archives nomination substitute); named footprint score 45.1. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.78668069, 46.89148852), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.5m, total 9.6m. Front face: W.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.9: "Brick label lintels, scroll brackets and wide bracketed eaves absent; veranda is a plain slab." Stage-5 fix in `sculpt.py` `refine()`: label-lintel bands, scroll veranda and eave brackets, wide overhanging eave slab, and square veranda columns with rail. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
