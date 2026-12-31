---
nrhp_ref: '94001072'
name: Grace Episcopal Church
state: north-dakota
county: Benson
city: Minnewaukan
address: 210 C Ave. S.
gers_id: 516848af-65e8-46b4-97ad-a4b6fd785b89
status: finished
held_reason: null
lon: -99.24787205
lat: 48.0706029
eave_height_m: 3.9
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001072
quality:
  verdict: PASS
  score: 3.8
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -99.24787205
  lat: 48.0706029
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d158fb3bdbcf58c01eda6c510b094840768bc058dfcf58c0c5c2b57f0a09484005d37a09dfcf58c097a6adb60709484060a0b5ecdacf58c0f0bd648808094840d158fb3bdbcf58c01eda6c510b094840
  bbox:
  - -99.248007
  - 48.0705479
  - -99.2477371
  - 48.0706579
publishable: true
---

# 94001072 — Grace Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

c.1903-05 Late Gothic Revival dressed granite fieldstone, rectangular one-story, fieldstone foundation/full basement, steep wood-shingle gable roof E-W, paired lancet windows north/south nearly under eaves, west triple pointed-arch windows with elongated center, east round window, southern gable-roofed vestry, brick chimney at vestry ridge, crenelated SW belfry/tower with paired pointed openings on three sides, main wooden doors + pointed overlight, six buttresses north wall + one SE corner, decorative shingles/bargeboard gable ends. Section 7 + Photos read/viewed.

Chosen GERS `516848af-65e8-46b4-97ad-a4b6fd785b89` v2, score 90.0, dist 0.0m,
area 180.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint, 180.6m2 rotated church rectangle.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-99.24787205, 48.0706029), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.9m, total 11.4m. Eave 3.9m, steep ridge c.7.8m, SW belfry total 11.4m from photos; Overture height 4.958m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
