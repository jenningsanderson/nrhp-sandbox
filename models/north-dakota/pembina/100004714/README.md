---
nrhp_ref: '100004714'
name: Icelandic Evangelical Lutheran Church
state: north-dakota
county: Pembina
city: Pembina
address: 415 Beaupre St. (AKA Adelaide St.)
gers_id: 56ac817a-1a79-4e53-8b94-9e3794c76e1f
status: finished
held_reason: null
lon: -97.24285615833332
lat: 48.96199860833334
eave_height_m: 4.6
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004714
quality:
  verdict: PASS
  score: 3.9
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3.5
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.24285615833332
  lat: 48.96199860833334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000077082d358c4f58c076b52627247b484018e9ea338c4f58c0775902df237b484017e64efa8c4f58c0651c23d9237b4840e84aa9f08c4f58c0fbfbd698217b4840b2adb02a8c4f58c00d39b69e217b4840538e6e298c4f58c0b3d9475d217b48408af2bb9f894f58c07e50bc6f217b48401391aba2894f58c03c759b26227b484084358419894f58c08f73f629227b4840cc12f81e894f58c0a653686a237b48405a6e1fa8894f58c0be953666237b4840ae6c7aab894f58c0412c9b39247b484077082d358c4f58c076b52627247b4840
  bbox:
  - -97.2429796
  - 48.9619557
  - -97.2427429
  - 48.962043
publishable: true
---

# 100004714 — Icelandic Evangelical Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Photos PDF not digitized/placeholder; photos in Text PDF where present, labelled in evidence.

## Evidence + match decision

Icelandic Evangelical Lutheran Church, 415 Beaupre St, Pembina. Section 7 + Text photos (Photos PDF not digitized): approx 27x52ft overall incl. front narthex, nave, chancel, SW service addition; white lap siding, 12:12 grey asphalt gable roof, square bell tower over narthex with tiered steeple and onion dome (lukovitsa), paired entry doors with arched transom, three Gothic lancet nave windows north, chancel lancet, shed-roof service addition. Footprint 17.3x9.7m matches 52x27ft; front west.

Chosen GERS `56ac817a-1a79-4e53-8b94-9e3794c76e1f` v1, score 39.5, 0.5m from
NRHP point, 144.0m2, sources ['OpenStreetMap']. Identity: certain: score 39.5, 0.5m, dims = nomination 27x52ft.
Anchor = footprint ring vertex-mean (-97.24285615833332, 48.96199860833334), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 12.5m. Nave eave 4.6m, ridge 8.6m, onion dome top 12.5m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
