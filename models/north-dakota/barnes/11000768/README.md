---
nrhp_ref: '11000768'
name: Green Consolidated School
state: north-dakota
county: Barnes
city: Valley City
address: 39 R St. SE.
gers_id: 0735e390-f267-4165-a440-5e8e05c10a18
status: finished
held_reason: null
lon: -98.1222085625
lat: 46.849034724999996
eave_height_m: 8.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000768
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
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
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.1222085625
  lat: 46.849034724999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000078634161d08758c0c99fb998b06c474011ebe813d48758c09a1b1da1b06c47408e68f118d48758c054f19073ac6c4740d5480158d38758c02b72e371ac6c474035684359d38758c0b4b74a66ab6c4740cb75093dd18758c0373a4261ab6c47406b56c73bd18758c060cd5c3bac6c4740bf40b566d08758c0374eaf39ac6c474078634161d08758c0c99fb998b06c4740
  bbox:
  - -98.1223204
  - 46.8489801
  - -98.1220935
  - 46.8491403
publishable: true
---

# 11000768 — Green Consolidated School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Photos PDF not digitized/placeholder; photos in Text PDF where present, labelled in evidence.

## Evidence + match decision

Green Consolidated School, 39 R St SE, Valley City vicinity. Section 7 (Photos PDF not digitized; Text photos): two-story frame, 48x42ft + 15x16ft two-story south entrance, full concrete basement, hipped roof exposed rafter tails, smaller hip over entrance, ribbons of six 1/1 windows east/west both stories (west upper sided over), tripartite window over entry, tall brick chimney south roof slope, rear addition. Overture-named Green Consolidated School footprint 242m from NRHP point, shape/dims converge.

Chosen GERS `0735e390-f267-4165-a440-5e8e05c10a18` v1, score 25.0, 242.3m from
NRHP point, 281.2m2, sources ['OpenStreetMap']. Identity: reassignment: named footprint 242m from point, dims/shape converge.
Anchor = footprint ring vertex-mean (-98.1222085625, 46.849034724999996), never the NRHP point.
Status: held — reassignment: NRHP point offset 242m; named footprint chosen, identity assumptive.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.4m, total 11.2m. Eave 8.4m basement + 2 stories (12ft ceilings), hip ridge 11.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
