---
nrhp_ref: '79001773'
name: Drayton United Methodist Church
state: north-dakota
county: Pembina
city: Drayton
address: ND 44
gers_id: 6389042d-4c00-4065-b2f4-7d55f5c6a1f8
status: finished
held_reason: null
lon: -97.17737591818182
lat: 48.56324736363637
eave_height_m: 7.6
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001773.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001773.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001773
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
  - 3.5
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.17737591818182
  lat: 48.56324736363637
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000002b8a57595b4b58c04c6f7f2e1a484840ca7be6f65c4b58c04c6f7f2e1a484840ca7be6f65c4b58c09ae4ec42184848402b8a57595b4b58c09ae4ec42184848402b8a57595b4b58c0c0289c381448484038d15389574b58c0c0289c381448484038d15389574b58c035c3578517484840208ce953584b58c035c3578517484840208ce953584b58c04c6f7f2e1a484840d2d4fc42594b58c07b91bf6a1b48484061ff756e5a4b58c07b91bf6a1b4848402b8a57595b4b58c04c6f7f2e1a484840
  bbox:
  - -97.1775491
  - 48.5631171
  - -97.1772178
  - 48.5633367
publishable: true
---

# 79001773 — Drayton United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Drayton United Methodist Church, ND 44, Drayton. Section 7 + Photos 1-3: yellow Drayton brick, sloped gabled roofs, limestone-coped parapet facade gable (west) with six tall round-arched window bays stepped, 1-story vestibule along west facade with seven rectangular windows, gable chancel east, hip pentagonal meeting room north, square brick corner steeple at south end of facade with pyramidal roof + hexagonal spire, limestone sills/pilaster caps, round-arched stained windows south. Footprint named exact, plan with north projection matches.

Chosen GERS `6389042d-4c00-4065-b2f4-7d55f5c6a1f8` v2, score 62.9, 2.1m from
NRHP point, 402.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: score 62.9, Overture name Drayton United Methodist Church.
Anchor = footprint ring vertex-mean (-97.17737591818182, 48.56324736363637), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.6m, total 16.5m. Nave eave 7.6m, ridge 11m, steeple 16.5m from Photos; Overture height 6.05m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
