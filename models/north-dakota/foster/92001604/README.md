---
nrhp_ref: '92001604'
name: Putnam, Thomas Nichols, House
state: north-dakota
county: Foster
city: Carrington
address: 533 Main St.
gers_id: 51e21187-32f6-4a38-bb77-2f3e1e96262d
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Palladian dormers,
  porch columns/pilasters improved; openings still sparse on side elevations and identity held/assumptive
  caps footprint.
lon: -99.1193095
lat: 47.4498184
eave_height_m: 7.0
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001604
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Palladian dormers,
    porch columns/pilasters improved; openings still sparse on side elevations and identity held/assumptive
    caps footprint.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -99.1193095
  lat: 47.4498184
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000048991e5ea1c758c06c3b12d495b94740f3322f2ca4c758c0adfc8dd195b94740cab3812aa4c758c02de8627891b947401f1a715ca1c758c0eb26e77a91b9474048991e5ea1c758c06c3b12d495b94740
  bbox:
  - -99.1193953
  - 47.4497519
  - -99.1192237
  - 47.4498849
publishable: false
---

# 92001604 — Putnam, Thomas Nichols, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

2.5-story American Foursquare / Neoclassical, faces south to Main, narrow wood clapboard painted light, asphalt shingle hip roof over wood shingles, wrap-around porch south + part east, portico across south porch and smaller east portico, Ionic porch columns, Doric corner pilasters, Palladian dormer windows each side, larger second-story Palladian east, red brick chimney NW corner, cast concrete block rock-face foundation/porch walls, bay windows east/west. Photos: front porch, hip roof, central front dormer, side dormers, chimney. Section 7 + Photos read/viewed.

Chosen GERS `51e21187-32f6-4a38-bb77-2f3e1e96262d` v1, score 31.2, dist 8.8m,
area 190.3m2, sources ['OpenStreetMap']. Identity: held assumptive nearest: 190.3m2 house footprint 8.8m from NRHP point, plan/facing converge.
Status: held — held: assumptive nearest <=25m (8.8m, score 31.2 <34).
Anchor = footprint ring vertex-mean (-99.1193095, 47.4498184), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 10.1m. Eave 7.0m (2.5 stories), hip ridge 10.1m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs nomination Photos): Palladian dormers enlarged with centre arch + side lights, east second-story Palladian side lights, regular windows added on south/east/west, Ionic column capitals and Doric corner pilasters with capitals. Regression check: foursquare/hip/wrap-porch massing and window regularity kept. Awaiting independent re-judge.
