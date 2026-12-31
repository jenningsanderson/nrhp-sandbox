---
nrhp_ref: '89001759'
name: US Post Office--Wahpeton
state: north-dakota
county: Richland
city: Wahpeton
address: 620 Dakota Ave.
gers_id: 5cc9597a-bc63-48a2-a6e3-3f2c34f5fcd6
status: finished
held_reason: null
lon: -96.6087012125
lat: 46.264178650000005
eave_height_m: 6.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001759
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -96.6087012125
  lat: 46.264178650000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000052d8a08af62658c072a36da1d0214740dbb80f8af72658c09b221ba3d021474099f7938cf72658c08b05195cce2147403111ca56f22658c0fc4a3151ce21474072d24554f22658c0a1270a99d021474095a58c6ef32658c0cba6b79ad0214740d766086cf32658c04d09d2d6d22147405ef98788f62658c05f46b1dcd221474052d8a08af62658c072a36da1d0214740
  bbox:
  - -96.6088592
  - 46.2641088
  - -96.6085406
  - 46.2642475
publishable: true
---

# 89001759 — US Post Office--Wahpeton

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

US Post Office, 620 Dakota Ave, Wahpeton. Section 7 + Photos 1-3: Classical Revival tile brick, dark beige/light brown pressed brick, stone sills/spring blocks/keystones, wood cornice, granite front steps, symmetrical south facade, large arched windows with semi-circular lights, central entrance, one tall story over basement, flat composition roof with parapet, rear loading wing. Footprint point-in T-plan matches.

Chosen GERS `5cc9597a-bc63-48a2-a6e3-3f2c34f5fcd6` v2, score 90.0, 0.0m from
NRHP point, 300.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint score 90.
Anchor = footprint ring vertex-mean (-96.6087012125, 46.264178650000005), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.6m, total 7.6m. Eave 6.6m tall story + raised basement, parapet 7.6m; Overture height 4.17m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
