---
nrhp_ref: '02000474'
name: Franklin School
state: north-dakota
county: Stutsman
city: Jamestown
address: 308 Second St. SW
gers_id: eba372f4-d7a7-41de-b733-171992c684f2
status: finished
held_reason: null
lon: -98.71213196666666
lat: 46.90797321111111
eave_height_m: 9.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000474
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 4
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -98.71213196666666
  lat: 46.90797321111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000007e7b8d1395ad58c0ee6d44413a7447401e81898997ad58c0fa77222d3a744740b82e466e97ad58c0eb80351834744740209095a993ad58c003f115383474474004fcbf8f8fad58c044e0a35934744740694e03ab8fad58c053d7906e3a744740ebde2f0b92ad58c0f4a0455b3a744740d39c610f92ad58c0887489343b7447409cd9531795ad58c017015f1b3b7447407e7b8d1395ad58c0ee6d44413a744740
  bbox:
  - -98.7123741
  - 46.9078398
  - -98.7118873
  - 46.9080568
publishable: true
---

# 02000474 — Franklin School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Franklin School (1909-10), 308 Second St SW, Jamestown. Section 7 + Photos 1-3: two-story Classical Revival, cream Roman brick, raised basement, 115x62ft with central rear bay +11ft, combination gabled/hipped/flat asphalt roof, metal cornice, limestone stringcourse, pink sandstone water table, central south bay with metal pediment, stone steps, limestone entrance surround, grouped sliding-sash windows, east/west central gabled bays with pilasters and paired arched window. Footprint 37.0x24.0m matches 115ft length + rear bay.

Chosen GERS `eba372f4-d7a7-41de-b733-171992c684f2` v2, score 33.7, 6.3m from
NRHP point, 795.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive nearest 6.3m (score 33.7<34); plan/dims converge with nomination 115x62ft + rear bay.
Anchor = footprint ring vertex-mean (-98.71213196666666, 46.90797321111111), never the NRHP point.
Status: held — assumptive nearest <=25m (6.3m, score 33.7<34); dims converge but identity flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.0m, total 11.5m. Eave 9.0m (raised basement + 2 stories), pediment/ridge 11.5m from Photos 1-3; Overture height 6.13m is a mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
