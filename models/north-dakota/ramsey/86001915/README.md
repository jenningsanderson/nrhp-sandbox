---
nrhp_ref: '86001915'
name: Locke Block
state: north-dakota
county: Ramsey
city: Devils Lake
address: 405 Fifth St.
gers_id: 3c5391e7-2bce-4466-9c69-178c1152b645
status: finished
held_reason: null
lon: -98.8597957
lat: 48.112551425
eave_height_m: 15.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001915.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001915.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001915
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.8597957
  lat: 48.112551425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fdeabb6c05b758c02e3bc43f6c0e484067da594f08b758c0feb627486c0e4840ea735a5c08b758c04ae361eb630e48408084bc7905b758c00e27d5e3630e4840fdeabb6c05b758c02e3bc43f6c0e4840
  bbox:
  - -98.8598853
  - 48.1124234
  - -98.8597061
  - 48.1126795
publishable: true
---

# 86001915 — Locke Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Locke Block 1909 4-story steel-frame retail/residential, brown pressed brick facades tan common brick south/east, flat roof, light tan brick quoins NW/NE/SW corners, dentiled consoled limestone cornice limestone-coped parapet, flat limestone lintels continuous sill bands 2nd-4th, single/double/triple double-hung windows, limestone plaque west, wooden pent roof over shop windows west/north, altered storefronts. Section 7 read; Photos PDF fetched.

Chosen GERS `3c5391e7-2bce-4466-9c69-178c1152b645` v1, score 90.0, dist 0.0m,
area 371.8m2, sources ['OpenStreetMap']. Identity: certain: point-in footprint score 90.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-98.8597957, 48.112551425), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 15.0m, total 16.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Dentiled consoled limestone cornice, quoins, sill bands, plaque and pent roof weak; brown pressed brick beige, side elevation blank. Stage-5 fix: brown pressed brick via baseColorFactor, dentiled consoled cornice brackets, quoins, continuous sill bands, limestone plaque, side pent roof and side-elevation window rhythm. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
