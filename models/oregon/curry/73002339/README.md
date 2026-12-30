---
nrhp_ref: '73002339'
nrhp_refs_all:
- '73002339'
name: Cape Blanco Lighthouse
state: oregon
county: Curry
county_slug: curry
city: Sixes
address: Westernmost part of Cape Blanco, W of Sixes
gers_id: 3f1f60d6-b2cb-45de-a7d5-1812270661a3
status: finished
publishable: true
held_reason: null
lon: -124.56366177391304
lat: 42.83701571304348
eave_height_m: 3.6
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73002339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73002339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73002339
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/73002339.py
model_file: models/oregon/curry/models-by-gers/3f1f60d6-b2cb-45de-a7d5-1812270661a3.gltf
index: models/oregon/curry/index.yaml
anchor:
  lon: -124.56366177391304
  lat: 42.83701571304348
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000170000001a321ea512245fc0887c3c99246b45407f9b6ad212245fc047e9d2bf246b45406182bf0413245fc07ca070d1246b4540d828eb3713245fc0ff2268cc246b4540c630276813245fc0f9ef66b2246b4540cc7a319413245fc017091280246b45401a8ba6b313245fc06aab483b246b45409103c0c213245fc0715413e9236b4540a9458ebe13245fc08f3fac92236b454043f34aa313245fc0be672442236b4540329f628b13245fc095ba641c236b45407f81c58613245fc06ce5ca45216b4540e449d23513245fc013e2804c216b454067ccc93013245fc06023a4c9206b4540796869b812245fc05a1eb5d3206b45402c8606bd12245fc066e0db4f216b4540e54c6e6f12245fc00ddd9156216b45407a234e8212245fc0ac2a453c236b4540852d2c6e12245fc05f8dfd76236b4540c1d2af6312245fc0712601c5236b454068cf656a12245fc0d6bd5f16246b45401a040c8112245fc06ad95a5f246b45401a321ea512245fc0887c3c99246b4540
  bbox:
  - -124.5637061
  - 42.8369381
  - -124.5636224
  - 42.8370611
  index_anchor_offset_m: 3.73
---

# 73002339 — Cape Blanco Lighthouse

Westernmost part of Cape Blanco, W of Sixes, Sixes, Curry County, Oregon.

Status **finished**. GERS `3f1f60d6-b2cb-45de-a7d5-1812270661a3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73002339.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73002339 — Cape Blanco Lighthouse, Sixes**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 59ft conical white brick tower,attached 1st gabled workroom 15.5x23ft,S gabled entrance portico,segmental 4/4 windows,gallery+lantern,photo station+tower
Model: eave 3.6 m, total 18.6 m; GERS 3f1f60d6-b2cb-45de-a7d5-1812270661a3; Overture footprint area 69 m2, queue height 18.0, floors None, match score 71.6. Bespoke script pipeline/manual/73002339.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/73002339.py; models/oregon/by-gers/3f1f60d6-b2cb-45de-a7d5-1812270661a3/model.gltf; models/oregon/by-gers/3f1f60d6-b2cb-45de-a7d5-1812270661a3/metadata.json; render1; render2; 73002339-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: gallery ring + lantern enlarged and tower beltcourse added per station photo/Sec7 (59ft tower). Regenerated bespoke script (no procedural generator), render3 saved: render3.
