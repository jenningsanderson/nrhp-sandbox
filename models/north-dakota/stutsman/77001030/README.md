---
nrhp_ref: '77001030'
name: Voorhees Chapel
state: north-dakota
county: Stutsman
city: Jamestown
address: Jamestown College campus
gers_id: f4abebe3-f248-4af5-bf7d-e0e6afe8207e
status: finished
held_reason: null
lon: -98.69977411666666
lat: 46.914483383333334
eave_height_m: 8.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001030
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
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -98.69977411666666
  lat: 46.914483383333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000ba139a1c6ac58c072f8a41309754740d7659d96c4ac58c0b8e0b1440c754740ed56e075c7ac58c0daaa24b20f754740828c800ac7ac58c02157ea5910754740999a046fc8ac58c0e5c2370312754740dbfcbfeac8ac58c098e3704111754740ce064fd7c9ac58c0f1564c5b12754740de6234e1cdac58c0067ef9090c754740f77c282cccac58c0660234000a7547400fdc37adcaac58c01717fd570c7547402d6bac0ecaac58c047b53e9b0b7547406353f87dc9ac58c041c4bc7d0c7547400ba139a1c6ac58c072f8a41309754740
  bbox:
  - -98.7000659
  - 46.9143395
  - -98.6994988
  - 46.9146227
publishable: true
---

# 77001030 — Voorhees Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Voorhees Chapel and Music Department, Jamestown College. Section 7 + Photos 1-3: cruciform auditorium/main block 81.5x43.5ft, raised basement, transept projecting NE, music wing SW, bell tower on SE elevation of wing, parapet gable roofs, dark red common-bond brick, segmental pointed stained-glass windows, compound concrete entrance arch with recessed porch, 5-stage buttresses with finials flanking entrance, wing 6/6 windows and pediment dormers with quatrefoil. Footprint named Voorhees Chapel, diagonal campus axis; u toward SE facade.

Chosen GERS `f4abebe3-f248-4af5-bf7d-e0e6afe8207e` v1, score 115.0, 0.0m from
NRHP point, 651.2m2, sources ['OpenStreetMap']. Identity: certain: point-in-footprint, Overture name Voorhees Chapel, cruciform plan matches.
Anchor = footprint ring vertex-mean (-98.69977411666666, 46.914483383333334), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.5m, total 17.0m. Chapel eave 8.5m, ridge 13m, bell tower 17m from Photos; no Overture height.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
