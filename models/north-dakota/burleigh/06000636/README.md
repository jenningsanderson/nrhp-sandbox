---
nrhp_ref: '06000636'
name: Grady, Fred and Gladys, House
state: north-dakota
county: Burleigh
city: Bismarck
address: 414 East Avenue F
gers_id: 25a10c4e-4b92-4076-901f-83784ac92c58
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Porch/oriel/tripartite
  additions present, but dormers/porch roof render as overlapping shards and Craftsman rafter tails/knee
  braces weak.
lon: -100.785338
lat: 46.8154725
eave_height_m: 4.7
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000636.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000636.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000636
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Porch/oriel/tripartite
    additions present, but dormers/porch roof render as overlapping shards and Craftsman rafter tails/knee
    braces weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -100.785338
  lat: 46.8154725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bf0cc688443259c06ebf7cb262684740bf0cc688443259c0228ac91b606847406d1adb6b413259c0228ac91b606847406d1adb6b413259c06ebf7cb262684740bf0cc688443259c06ebf7cb262684740
  bbox:
  - -100.785433
  - 46.815433
  - -100.785243
  - 46.815512
publishable: false
---

# 06000636 — Grady, Fred and Gladys, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Craftsman bungalow 1.5-story, lapped siding ground + wood shingles upper, side-facing gable, gabled wall dormers front (south, paired windows) + rear, gabled porch on square posts/knee wall with diamond shingles, exposed rafter tails/knee braces, oriel window east with shed roof, tripartite front window, rear flat-roof ell + attached garage. Photo viewed (south+east).

Chosen GERS `25a10c4e-4b92-4076-901f-83784ac92c58` v1, score 36.0, dist 4.0m,
area 127.3m2, sources ['OpenStreetMap']. Identity: score 36.0 but margin over 2nd candidate only 1.0; held.
Status: held pending judge. Held: match margin only 1.0 over second candidate; identity held.
Anchor = footprint ring vertex-mean (-100.785338, 46.8154725), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.7m, total 7.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): porch posts/knee wall, rafter tails, knee braces, enlarged oriel and tripartite front window made legible; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
