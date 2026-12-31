---
nrhp_ref: '76001353'
name: U.S. Post Office and Courthouse
state: north-dakota
county: Burleigh
city: Bismarck
address: 304 E. Broadway
gers_id: 3574d085-592c-42c3-bb70-a23e0ab7bf41
status: finished
held_reason: null
lon: -100.7871851
lat: 46.8068484
eave_height_m: 12.2
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001353.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001353.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001353
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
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
  lon: -100.7871851
  lat: 46.8068484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d668835d5e3259c003cfbd874b674740e473dd4a653259c0c74043a44b674740f6c7c562653259c0fdee67c240674740b205ce635e3259c0387de2a540674740650c62565e3259c059b1aec046674740f1868fe3623259c0232823d34667474068e89fe0623259c09439f13048674740112510655e3259c0c9c27c1e48674740d668835d5e3259c003cfbd874b674740
  bbox:
  - -100.7874381
  - 46.8066604
  - -100.7870079
  - 46.8069959
publishable: true
---

# 76001353 — U.S. Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

US Post Office & Courthouse: 3 stories over raised basement, 100ft Broadway (south) x ~115ft deep after 1937, limestone ashlar, granite basement, banded rustication, arched ground windows, string courses/frieze, 3rd-floor colonnade recessed windows, hipped red-tile roof, broad central staircase 3 bays, 7 bays south/8 sides. Photo viewed (south+west).

Chosen GERS `3574d085-592c-42c3-bb70-a23e0ab7bf41` v2, score 90.0, dist 0.0m,
area 1101.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident: point-in-footprint, score 90.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-100.7871851, 46.8068484), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.2m, total 15.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): arched ground-floor windows enlarged on the south front and the third-floor colonnade made legible with columns over bay piers (7-bay rhythm); documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
