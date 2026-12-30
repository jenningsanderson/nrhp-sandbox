---
nrhp_ref: '85002978'
name: Barnes County Courthouse
state: north-dakota
county: Barnes
city: Valley City
address: 491 Second Ave. NW
gers_id: 992c6c0d-5140-4e45-b8d5-ebfc2baa5b53
status: finished
held_reason: null
lon: -98.00551630714286
lat: 46.927177907142855
eave_height_m: 14.5
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002978.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002978.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002978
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
  lon: -98.00551630714286
  lat: 46.927177907142855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000f500cc6b5b8058c00e791563aa76474096e1896a5b8058c0d9655309aa7647407222b0285b8058c002e5000baa76474026bc4e34598058c050de6c18aa764740a9273d1d598058c0e59d4319aa76474008477f1e598058c01ab10573aa764740bcb5a73f568058c00ea72787aa76474080272d5c568058c0e60e513bb2764740e487a5dc588058c0b157b329b276474002e66be0588058c0d413f131b3764740950c00555c8058c08d1f741ab376474077ae39515c8058c0d5a35f11b27647404df8a57e5e8058c0f2ea1c03b2764740888620625e8058c01a83f34eaa764740f500cc6b5b8058c00e791563aa764740
  bbox:
  - -98.0057675
  - 46.9270641
  - -98.0052642
  - 46.9273436
publishable: true
---

# 85002978 — Barnes County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Barnes County Courthouse, 491 Second Ave NW, Valley City. Section 7 + Photo 1 (from south): large three-story + basement, brick/tile, Indiana limestone facing, 125ft composition, central portico columns/pediment over south entry, balustrade above cornice, three-part horizontal composition, regular windows (glass block replacements), flat roof. Footprint named exact 38x31m with south portico projection.

Chosen GERS `992c6c0d-5140-4e45-b8d5-ebfc2baa5b53` v2, score 115.0, 0.0m from
NRHP point, 1057.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in, Overture name Barnes County Courthouse, score 115.
Anchor = footprint ring vertex-mean (-98.00551630714286, 46.927177907142855), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 14.5m, total 16.0m. Eave/cornice 14.5m three stories + basement, pediment 16m; Overture height 12.77m corroborates.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
