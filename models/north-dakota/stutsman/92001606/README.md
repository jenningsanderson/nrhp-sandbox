---
nrhp_ref: '92001606'
name: Grace Episcopal Church
state: north-dakota
county: Stutsman
city: Jamestown
address: Jct. of 2nd Ave. NE. and 4th St. NE., NW corner
gers_id: 3112c4eb-deb2-421b-b918-19cd5e3c4dbc
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Merged 9065m2 Business
  Center footprint unchanged (church at NW corner, anchor unverified); parish hall remains a blank flat-roofed
  block.
lon: -98.70645068333333
lat: 46.91129940833333
eave_height_m: 5.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001606.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001606.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001606
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Merged 9065m2
    Business Center footprint unchanged (church at NW corner, anchor unverified); parish hall remains
    a blank flat-roofed block.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -98.70645068333333
  lat: 46.91129940833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c845b58828ad58c0aea6a1fc937447408009810129ad58c018714bf5ae744740bc163e6c33ad58c0a19c0d9eae74474015037f5333ad58c015e06014a97447406d4210d635ad58c08c2a68ffa8744740eabf18db35ad58c08b9af91faa7447401350977b37ad58c0cce5ab89aa7447404907358d37ad58c0caeda87bae744740a4085f4e3fad58c0064e113bae744740feaf84ff3ead58c0fd9a51989c744740e0826c593ead58c00fd8309e9c7447409977e62f3ead58c01a01704793744740c845b58828ad58c0aea6a1fc93744740
  bbox:
  - -98.7069889
  - 46.9107446
  - -98.705599
  - 46.9115893
publishable: false
---

# 92001606 — Grace Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Grace Episcopal Church, 2nd Ave NE & 4th St NE NW corner, Jamestown. Section 7 + Photos 1-3: one-story fieldstone Gothic Revival, 1884 gabled nave offset chancel east, south entry porch, vestry north, 1890 flat-roofed parish hall rear (+35ft), 1913 chancel extension + organ bay south, steep gable, pointed-arch stained glass with stone tracery, stepped buttress caps, concrete raking ending in cross, no tower. Overture footprint is merged Jamestown Business Center (9065m2, point-in); church modelled at NW corner near NRHP point, business centre excluded.

Chosen GERS `3112c4eb-deb2-421b-b918-19cd5e3c4dbc` v2, score 90.0, 0.0m from
NRHP point, 9064.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: point-in merged Business Center footprint (score 90); church at NW corner, principal only.
Anchor = footprint ring vertex-mean (-98.70645068333333, 46.91129940833333), never the NRHP point.
Status: held — merged oversize footprint (9065m2); church placed at NW corner near NRHP point, anchor unverified.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.5m, total 11.0m. Nave eave 5.5m, ridge 9.5m, gable cross 11m from Photos; Overture height is complex mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): blank elevations opened to the documented rhythm (west/north lancets, parish-hall south/north windows), organ bay volume with lancet added south, stepped buttress caps completed on both nave sides, foundation band and gable cross added. Merged Business Center footprint trap unchanged (church at NW corner, anchor unverified); pointed-arch rhythm kept regular. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
