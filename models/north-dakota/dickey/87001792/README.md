---
nrhp_ref: '87001792'
name: Klein and Sutmar Block
state: north-dakota
county: Dickey
city: Oakes
address: 419 Main Ave.
gers_id: a61441e3-0749-4eb1-82ab-621828b562da
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Pressed-metal facade
  still cluttered and nine-window rhythm/storefronts only partly legible vs photo; rear merged, identity
  assumptive nearest.
lon: -98.09471397499999
lat: 46.1385944
eave_height_m: 8.6
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001792.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001792.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001792
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Pressed-metal
    facade still cluttered and nine-window rhythm/storefronts only partly legible vs photo; rear merged,
    identity assumptive nearest.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -98.09471397499999
  lat: 46.1385944
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000caece2ec0c8658c084dacaa6b71147409a513de30c8658c0ba522a3cc311474002f04fa9128658c01f8e6445c3114740fcea60b3128658c0e91505b0b7114740caece2ec0c8658c084dacaa6b7114740
  bbox:
  - -98.0948914
  - 46.1384171
  - -98.0945366
  - 46.1387717
publishable: false
---

# 87001792 — Klein and Sutmar Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Two-story commercial block 75ft frontage x100ft deep, ornate pressed-metal south facade wrapping east one bay, Corinthian columns in relief around nine second-floor windows, floral bases, corbelled arch, paterae architrave, bracketed frieze, dentil cornice/parapet with Klein and Sutmar name, large glass storefronts, brick sides, flat roof. Photo viewed (left).

Chosen GERS `a61441e3-0749-4eb1-82ab-621828b562da` v1, score 22.3, dist 17.7m,
area 1069.4m2, sources ['OpenStreetMap']. Identity: assumptive: nearest footprint 17.7m score 22.3, 75ft frontage convergence, rear merged; held.
Status: held pending judge. Held: assumptive nearest; merged footprint incl. rear additions, held.
Anchor = footprint ring vertex-mean (-98.09471397499999, 46.1385944), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.6m, total 9.7m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Pressed-metal facade strengthened: relief columns with floral bases/capitals around the nine upper windows (dark glass), corbelled arch band, paterae architrave, bracketed frieze, enlarged name-parapet panel, larger storefront glass, and the one-bay east wrap window. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
