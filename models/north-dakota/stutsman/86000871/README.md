---
nrhp_ref: '86000871'
name: Elizabeth Apartments
state: north-dakota
county: Stutsman
city: Jamestown
address: 402 Second Ave. NW
gers_id: fc05f464-1971-469b-b46e-a28600ac0fa7
status: finished
held_reason: null
lon: -98.709708
lat: 46.9118426
eave_height_m: 10.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000871
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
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
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.709708
  lat: 46.9118426
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000019af795567ad58c06ba63110ba7447400220387870ad58c0838cdbc3b9744740bb2bbb6070ad58c015731074b4744740d1bafc3d67ad58c0fd8c66c0b474474019af795567ad58c06ba63110ba744740
  bbox:
  - -98.7099896
  - 46.911757
  - -98.7094264
  - 46.9119282
publishable: true
---

# 86000871 — Elizabeth Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Elizabeth Apartments, 402 Second Ave NW, Jamestown. Section 7 + Photo 1 (view NE): 2.5-story rectangular, 60x140ft, Hebron tile stucco light tan upper/darker raised basement, red pressed brick trim, corner quoining, brick courses, flat roof cast-stone parapet cap, recessed entries centre of symmetrical facades, regular double-hung windows. Footprint 42.8x18.9m = 140x62ft exact.

Chosen GERS `fc05f464-1971-469b-b46e-a28600ac0fa7` v2, score 38.0, 2.0m from
NRHP point, 765.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: score 38, footprint dims = nomination 60x140ft.
Anchor = footprint ring vertex-mean (-98.709708, 46.9118426), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.2m, total 10.8m. Eave 10.2m raised basement + 2.5 stories, parapet 10.8m; Overture height 6.92m is a mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
