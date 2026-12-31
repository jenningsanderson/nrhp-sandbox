---
nrhp_ref: '89002303'
name: Leach Public Library
state: north-dakota
county: Richland
city: Wahpeton
address: 417 Second Ave. N.
gers_id: 435fdaef-3990-41e7-85fd-c61eb0d4346a
status: finished
held_reason: null
lon: -96.60620645
lat: 46.264641499999996
eave_height_m: 7.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002303
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -96.60620645
  lat: 46.264641499999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000810de3c9c92658c0b05582c5e12147407fe4315ece2658c01591bccee121474067a26362ce2658c0655419c6dd21474069cb14cec92658c00019dfbcdd214740810de3c9c92658c0b05582c5e1214740
  bbox:
  - -96.6063467
  - 46.2645794
  - -96.6060662
  - 46.2647036
publishable: true
---

# 89002303 — Leach Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Leach Public Library, 417 Second Ave N, Wahpeton. Section 7 + Photos 1-3: Neo-Classical, one tall story + raised basement, hipped roof, buff brick variegated, large arched windows rhythmic with soldier coursing/limestone sills, basement windows, limestone cornice/frieze tablets, flush central entrance with engaged Ionic columns/Classical cornice, terraced lawn. Main facade east (photo looking SW), footprint named exact 21.6x13.7m.

Chosen GERS `435fdaef-3990-41e7-85fd-c61eb0d4346a` v2, score 50.9, 14.1m from
NRHP point, 294.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: score 50.9, Overture name Leach Public Library.
Anchor = footprint ring vertex-mean (-96.60620645, 46.264641499999996), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.8m, total 9.6m. Eave 7.8m tall story + basement, hip ridge 9.6m; Overture height 7.12m corroborates.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
