---
nrhp_ref: 05000913
name: Mizpah Lodge Building
state: north-dakota
county: Ransom
city: Sheldon
address: 260 Front St.
gers_id: 17164c5a-6037-44c2-8e53-36ea1d18bd85
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Long walls remain
  near-blank and three-bay facade/keystone still small in render; west strip improved but roof/parapet
  silhouette weak.
lon: -97.49217348
lat: 46.58921136
eave_height_m: 7.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000913.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000913.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000913
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Long walls remain
    near-blank and three-bay facade/keystone still small in render; west strip improved but roof/parapet
    silhouette weak.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.49217348
  lat: 46.58921136
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b96a436a7f5f58c03320d6766e4b4740821dff05825f58c0c84109336d4b47404739984d805f58c0d7d9907f664b47407e86dcb17d5f58c042b85dc3674b4740b96a436a7f5f58c03320d6766e4b4740
  bbox:
  - -97.492311
  - 46.5890655
  - -97.4920468
  - 46.5893086
publishable: false
---

# 05000913 — Mizpah Lodge Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Two-story salmon-brick block c.30x80ft over granite cellar, common wall west with single-story brick block; facade three bays between corner pilasters, center four-light deadlight flanked by 1/1 sash, flanking larger 1/1 sash, red sandstone sill/lintel bands, keystone/name block, stepped corbeled cornice, altered storefront with glass-block transom. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `17164c5a-6037-44c2-8e53-36ea1d18bd85` v2, score 29.1, dist 10.9m,
area 311.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: held assumptive nearest: 311.7m2 footprint 10.9m from NRHP point; long axis and 24m length converge with 80ft nomination length, width includes west strip.
Status: held pending judge. Held: assumptive nearest <=25m (10.9m, score 29.1 <34); footprint 311.7m2 wider than nomination 30x80ft block, west single-story common-wall strip interpreted.
Anchor = footprint ring vertex-mean (-97.49217348, 46.58921136), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.2m, total 7.8m. Eave 7.2m two-story block from photos; parapet total 7.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stepped corbeled cornice (3 offset bands), corner pilasters, enlarged keystone/name block, centre deadlight with mullions, glass-block transom bands with dividers, and storefront windows + parapet band on the west single-story strip so it no longer reads as a shed wing. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
