---
nrhp_ref: '92000344'
name: Krause, Fred, House
state: north-dakota
county: Mercer
city: Hazen
address: 321 W. Main St.
gers_id: db54ef92-3ba1-400a-8478-a7d107afccde
status: finished
held_reason: null
lon: -101.62909901333333
lat: 47.294194653333335
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000344
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -101.62909901333333
  lat: 47.294194653333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000cb8c6d08446859c01a55e12aaaa54740cb8c6d08446859c03f373465a7a547401ecd4708456859c03f373465a7a547401ecd4708456859c0bd303e71a5a54740e4d1d73d436859c0bd303e71a5a54740e4d1d73d436859c088ef69f3a4a5474032755776416859c088ef69f3a4a5474032755776416859c03f373465a7a54740ea3823ef416859c03f373465a7a54740ea3823ef416859c01a55e12aaaa54740c6038019426859c01a55e12aaaa54740c6038019426859c03854e7acaaa54740efc110de436859c03854e7acaaa54740efc110de436859c01a55e12aaaa54740cb8c6d08446859c01a55e12aaaa54740
  bbox:
  - -101.6292134
  - 47.2940964
  - -101.6289955
  - 47.2942711
publishable: true
---

# 92000344 — Krause, Fred, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Fred Krause House, 321 W Main St, Hazen. Section 7 + photos viewed: 2-story frame American Foursquare, roughly square, hipped roof deep soffit (2ft overhang) asphalt shingles, symmetrical massing, intact siding, 2-story front (north) porch+balcony spanning facade on 6 square columns, central entry flanked broad plate-glass windows with beveled/leaded transoms, shutters, central brick chimney, rear laundry/garage additions elongating plan south, poured concrete foundation.
Match: certain: point-in-footprint score 90.
Chosen GERS `db54ef92-3ba1-400a-8478-a7d107afccde` v2, score 90.0, 0.0m from
NRHP point, 228.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-101.62909901333333, 47.294194653333335), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 9.8m. Eave 7.0m/ridge 9.8m from 2-story Foursquare form.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Two-story porch/balcony made readable: six larger columns with balcony capitals, dense railings front and sides at both levels, porch deck; rear laundry/garage addition given windows/door on rear and sides; plate-glass transom bands and shutters added; centred on footprint extent. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
