---
nrhp_ref: '84003009'
nrhp_refs_all:
- '84003009'
name: Barnum Hotel
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 204 N. Front St.
gers_id: f0081e71-361f-4b98-a63d-4da7ff8f6deb
status: finished
publishable: true
held_reason: null
lon: -122.8748049
lat: 42.32833545714285
eave_height_m: 13.8
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003009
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
source_script: pipeline/manual/84003009.py
model_file: models/oregon/jackson/models-by-gers/f0081e71-361f-4b98-a63d-4da7ff8f6deb.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.8748049
  lat: 42.32833545714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000070000003fd7080ef9b75ec0f1811dff052a4540c0eecfa0fcb75ec05e7b0b900d2a4540d5a82caf01b85ec03756bd57082a4540b9f479d6ffb75ec09e89fa6e042a45408a79b18bfdb75ec062dba2cc062a454026169dd1fbb75ec08dae7724032a45403fd7080ef9b75ec0f1811dff052a4540
  bbox:
  - -122.8751028
  - 42.3282209
  - -122.8745761
  - 42.3285389
  index_anchor_offset_m: 13.88
---

# 84003009 — Barnum Hotel

204 N. Front St., Medford, Jackson County, Oregon.

Status **finished**. GERS `f0081e71-361f-4b98-a63d-4da7ff8f6deb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003009.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003009 — Barnum Hotel, Medford**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 4st American Renaissance hotel,ivory glazed brick W/S,rusticated concrete 1st,plate glass,concrete flat-arch lintels keystones,stepped parapet flat roof,photo W/S
Model: eave 13.8 m, total 14.8 m; GERS f0081e71-361f-4b98-a63d-4da7ff8f6deb; Overture footprint area 757 m2, queue height 4.8377685546875, floors None, match score 55.0. Bespoke script pipeline/manual/84003009.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/84003009.py; models/oregon/by-gers/f0081e71-361f-4b98-a63d-4da7ff8f6deb/model.gltf; models/oregon/by-gers/f0081e71-361f-4b98-a63d-4da7ff8f6deb/metadata.json; render1; render2; 84003009-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: stepped parapet crests, rusticated ground-floor band and plate-glass storefront added per W/S photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
