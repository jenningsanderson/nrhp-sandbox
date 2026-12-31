---
nrhp_ref: '76001354'
name: U.S. Post Office and Courthouse
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 102 N. 4th St.
gers_id: dcee6772-0a66-49b5-bac8-0c59394bf6f0
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; 5-bay rusticated
  front now present but old+new windows overlap as paired arch/rect X-shards and central entry is not
  legible.
lon: -97.032754375
lat: 47.92555025
eave_height_m: 12.0
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001354
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; 5-bay rusticated
    front now present but old+new windows overlap as paired arch/rect X-shards and central entry is not
    legible.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.032754375
  lat: 47.92555025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000043dc4191134258c09ec59cb179f6474017be1990184258c0ad32535a7ff647405c2a25ba1d4258c05ec8d92a77f6474053a8b8bb184258c04f5b238271f6474043dc4191134258c09ec59cb179f64740
  bbox:
  - -97.0330644
  - 47.925339
  - -97.0324443
  - 47.9257615
publishable: false
---

# 76001354 — U.S. Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

U.S. Post Office & Courthouse (1906, James Knox Taylor), 3 stories + basement, flat parapeted roof, 5-bay principal facade 98ft, cream-yellow brick + cut limestone, granite ashlar basement, rusticated first story; text + photos viewed.

Chosen GERS `dcee6772-0a66-49b5-bac8-0c59394bf6f0` v1, area 1084.9m2, sources ['OpenStreetMap'].
Identity: certain: point-in footprint, score 90, 1084.9m2. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0327543750, 47.9255502500), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.0m, total 12.9m. Principal footprint frame 49.42 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 3.0: "5-bay 98ft principal facade, rusticated first story and limestone detailing absent; long facade near-blank." Stage-5 fix in `sculpt.py` `refine()`: 5-bay S principal facade with rusticated first-story bands, pilasters, tall arched + upper sash, arched entry/steps and limestone cornice (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
