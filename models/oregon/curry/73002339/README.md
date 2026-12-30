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
lon: -124.5636598
lat: 42.836982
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
