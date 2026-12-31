---
nrhp_ref: '83004060'
name: Webb Brothers Block
state: north-dakota
county: Burleigh
city: Bismarck
address: 317 E. Main Ave.
gers_id: 433a6b59-5ec3-46a4-aeff-54b7cf28682e
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Merged-block low
  slab unchanged; A-B-A-C-A rhythm, gabled parapet and friezes/cornices remain weak.
lon: -100.7867833
lat: 46.8051184
eave_height_m: 8.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004060
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Merged-block low
    slab unchanged; A-B-A-C-A rhythm, gabled parapet and friezes/cornices remain weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -100.7867833
  lat: 46.8051184
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000415b1833533259c0f59782da146747400ded52d9663259c025a6553e156747406002b7ee663259c0b21d424b0d674740f0d302c5593259c02f3f26080d6747401f6fa8ce593259c0e3f5059909674740d498b5b9563259c0d7bd15890967474039bde6b0563259c0dce4a6bc0c67474029305349533259c03beddfab0c674740415b1833533259c0f59782da14674740
  bbox:
  - -100.7875325
  - 46.8049785
  - -100.7863281
  - 46.8053358
publishable: false
---

# 83004060 — Webb Brothers Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Webb Brothers Block: 2-story Classical Revival brick, red sandstone sills/heads, north facade A-B-A-C-A rhythm, east A-B-A, squared parapets corbelled dentils/ornate friezes/heavy cornices, gabled parapet B bay east, wreath/garland friezes, 1/1 upper sash, altered ground floor. Photo viewed (from northeast). Footprint 2648m2 merged; NE portion modelled.

Chosen GERS `433a6b59-5ec3-46a4-aeff-54b7cf28682e` v2, score 90.0, dist 0.0m,
area 2648.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: merged footprint; portion modelled, held.
Status: held pending judge. Held: merged footprint 2648m2; NE portion modelled, identity held.
Anchor = footprint ring vertex-mean (-100.7867833, 46.8051184), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.6m, total 9.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): A-B-A-C-A / A-B-A pier rhythm, enlarged gabled parapet bays, heavy dentil cornices and wreath-frieze discs; merged-block silhouette raised; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
