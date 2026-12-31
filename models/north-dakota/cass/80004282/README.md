---
nrhp_ref: '80004282'
name: Dibley House
state: north-dakota
county: Cass
city: Fargo
address: 331 8th Ave., S
gers_id: e651099b-e26a-4510-aaf8-43c0e8fe06a4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Wrap porch, dormers
  and rear wing improved; multi-lite sash sparse/X and porch rails spindly.
lon: -96.78297792
lat: 46.866826679999996
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004282
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Wrap porch, dormers
    and rear wing improved; multi-lite sash sparse/X and porch rails spindly.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.78297792
  lat: 46.866826679999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c8cf46ae1b3258c0efd984c5f26e4740c8cf46ae1b3258c0e359dd45f36e474093d38d661b3258c0e359dd45f36e474093d38d661b3258c0366ca521f46e4740c8cf46ae1b3258c0366ca521f46e4740c8cf46ae1b3258c0355200d6f46e47407aa290091d3258c0355200d6f46e47407aa290091d3258c0edcd14dff56e474038c76fc01d3258c0edcd14dff56e474038c76fc01d3258c0efd984c5f26e4740c8cf46ae1b3258c0efd984c5f26e4740
  bbox:
  - -96.7830659
  - 46.8667838
  - -96.7829224
  - 46.8668784
publishable: false
---

# 80004282 — Dibley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1906 Dibley House: 2.5-story wood Colonial/Classical Revival, white lap siding, concrete-block foundation, steep hipped roof with hipped dormers E/S/W, lower gabled kitchen wing, wrap-around front porch with Greek columns, multi-lite upper sash; photo viewed.

Chosen GERS `e651099b-e26a-4510-aaf8-43c0e8fe06a4` v2, area 83.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: held: reassigned to named Dibley House footprint 79m away; nearer unnamed houses rejected. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.78297792, 46.866826679999996), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 10.6m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.9: "Lower gabled kitchen wing, wrap porch extent and multi-lite sash weak; footprint small for house+porch." Stage-5 fix in `sculpt.py` `refine()`: lower gabled rear kitchen wing, wrap-porch E leg with columns/rails, regular multi-lite upper sash, and E/W hipped dormers. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
