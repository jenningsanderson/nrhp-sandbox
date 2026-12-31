---
nrhp_ref: '85002991'
name: Stark County Courthouse
state: north-dakota
county: Stark
city: Dickinson
address: Third St. N
gers_id: 6fbb1e63-363b-46d9-a90a-eebb1fd772d1
status: finished
held_reason: null
lon: -102.78447373548387
lat: 46.88225009032258
eave_height_m: 13.5
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002991.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002991.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002991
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
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -102.78447373548387
  lat: 46.88225009032258
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f0000008528ba8935b259c0610b30e2f17047403255d57036b259c037ba9404f2704740ba4fe9bb36b259c0a44ee559ee7047408a52e7f637b259c03337df88ee704740611bf16437b259c0f9a9e0a6f57047408f37f92d3ab259c064744012f6704740f4b74e6d3ab259c090ff5dfaf2704740942243d83ab259c0519841c6ed7047405994c8f43ab259c0f8c84164ec704740a8debf1e38b259c0f83e0bf8eb70474066063b0f38b259c0991c2dbdec704740a8120ab636b259c08db62a89ec704740b48f15fc36b259c012e96d22e970474086b8286934b259c0779a71bfe87047402d87cc4b34b259c088a3062eea7047408c1cd8e033b259c07c6b161eea704740f7e9d38533b259c09ab2d30fea704740ec27ad0933b259c065fb35fee9704740e04e7d7b32b259c0478666e8e97047405754693032b259c0230ca8dce970474058ca32c431b259c0ac938ecde97047406461e35531b259c00b9cc7bce97047405e73fd7131b259c006cb225ee87047400c5064f72eb259c0543a58ffe7704740cba88d452eb259c0026553aef0704740db52623230b259c02b4025f8f07047401121095630b259c09d5d633cef7047409fa40a9032b259c0ebb2f391ef7047401573107434b259c0ea0e18daef7047402166e54d34b259c0d22236b3f17047408528ba8935b259c0610b30e2f1704740
  bbox:
  - -102.7848484
  - 46.88208
  - -102.7840742
  - 46.8825095
publishable: true
---

# 85002991 — Stark County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Stark County Courthouse (1937), Third St N, Dickinson. Section 7 + Photo 22 viewed: Art Moderne, main 3-story flat-roof block, 1-story flat-roof wing projecting each corner, light buff Hebron brick, Indiana limestone base+trim, tall narrow window strips with stone spandrels, carved stone spandrels above 1st-floor front windows/doors, southeast front entrance steps, reflective glass replacements noted.
Match: certain: point-in-footprint score 115, Overture name Stark County Courthouse; merged outline incl corner wings.
Chosen GERS `6fbb1e63-363b-46d9-a90a-eebb1fd772d1` v3, score 115.0, 0.0m from
NRHP point, 1421.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-102.78447373548387, 46.88225009032258), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 13.5m, total 14.3m. Eave 13.5m from photo 3-story block; wings 5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
