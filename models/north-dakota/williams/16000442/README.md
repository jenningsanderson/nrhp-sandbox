---
nrhp_ref: '16000442'
name: Creaser Building
state: north-dakota
county: Williams
city: Williston
address: 224 Main St.
gers_id: d0499c66-8ce2-4a1f-b2a5-4433297ef95d
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Main/Broadway storefronts
  and regular 4x6.8ft upper windows still read as slits/stripes on visible faces; volume inferred within
  merged 1,662m2 block.
lon: -103.62117657499999
lat: 48.146254891666665
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000442.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000442.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000442
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Main/Broadway
    storefronts and regular 4x6.8ft upper windows still read as slits/stripes on visible faces; volume
    inferred within merged 1,662m2 block.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -103.62117657499999
  lat: 48.146254891666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000002158552fbfe759c0b62b9908c0124840764e5887c8e759c033afd980be124840c4a92050c7e759c03acb2c42b1124840a9633a19c1e759c075c93846b21248408b4a8f4bc1e759c05c397b67b4124840030b60cac0e759c0e5ee737cb4124840e5f1b4fcc0e759c0b41ce8a1b6124840c2ab4088bfe759c091fe4ddeb612484003b2d7bbbfe759c042e50412b912484045d2133bbfe759c0605ad427b912484068bfffa0bfe759c064f1f67bbd124840ce14dff5bee759c093a3a597bd1248402158552fbfe759c0b62b9908c0124840
  bbox:
  - -103.6216143
  - 48.1460345
  - -103.6210303
  - 48.1464854
publishable: false
---

# 16000442 — Creaser Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Two-story masonry commercial block 96.5ft E-W x24ft N-S, blond/dark-red brick banding, expressed structural bays, large storefronts west Main St and north Broadway, 14ft first floor, regular 4x6.8ft upper windows, red-brick pilasters past parapet, flat roof. Text read; Photos not digitized.

Chosen GERS `d0499c66-8ce2-4a1f-b2a5-4433297ef95d` v2, score 90.0, dist 0.0m,
area 1661.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain identity point-in-footprint score 90 but footprint is merged block 1662m2; corner volume per nomination dims, held.
Status: held pending judge. Held: point-in merged downtown footprint; 96.5x24ft corner volume modelled within outline, held.
Anchor = footprint ring vertex-mean (-103.62117657499999, 48.146254891666665), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.6m, total 9.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Expressed structural bays strengthened (full-height red pilasters with caps past the parapet on Broadway), plate-glass storefronts enlarged on Main/Broadway with transom/bulkhead bands, brick banding added, upper 4x6.8ft windows darkened in a regular rhythm; depth tightened toward the documented 24ft within the merged footprint. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
