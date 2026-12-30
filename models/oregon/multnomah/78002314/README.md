---
nrhp_ref: '78002314'
nrhp_refs_all:
- '78002314'
name: First Church of Christ, Scientist
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1813 NW Everett St.
gers_id: 0e8e33c6-36c4-49e8-8871-6b2b1d64ad03
status: finished
publishable: true
held_reason: null
lon: -122.68985809
lat: 45.52517184
eave_height_m: 11.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002314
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
source_script: pipeline/manual/78002314.py
model_file: models/oregon/multnomah/models-by-gers/0e8e33c6-36c4-49e8-8871-6b2b1d64ad03.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68985809
  lat: 45.52517184
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000a000000149271312bac5ec0f86bb2463dc34640e4dfc2152bac5ec07f68e6c935c3464057a7148527ac5ec0859be7e335c346409868908227ac5ec0c7a41a5135c346401d250a8824ac5ec0e519ea6635c34640a6c3f98a24ac5ec0617d4d2036c3464078efa83121ac5ec03e31a13836c34640dd41ec4c21ac5ec06308008e3dc34640c965924726ac5ec0f294d5743dc34640149271312bac5ec0f86bb2463dc34640
  bbox:
  - -122.6901363
  - 45.5250646
  - -122.689526
  - 45.525316
  index_anchor_offset_m: 3.74
---

# 78002314 — First Church of Christ, Scientist

1813 NW Everett St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0e8e33c6-36c4-49e8-8871-6b2b1d64ad03`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002314.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002314 — First Church of Christ, Scientist, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 3st Beaux Arts Classicism cut-stone church,rectangular S-oriented,domed auditorium core,pedimented portico,arched windows,photo S main facade
Model: eave 11.0 m, total 16.5 m; GERS 0e8e33c6-36c4-49e8-8871-6b2b1d64ad03; Overture footprint area 1220 m2, queue height 10.45451545715332, floors None, match score 55.0. Bespoke script pipeline/manual/78002314.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/78002314.py; models/oregon/by-gers/0e8e33c6-36c4-49e8-8871-6b2b1d64ad03/model.gltf; models/oregon/by-gers/0e8e33c6-36c4-49e8-8871-6b2b1d64ad03/metadata.json; render1; render2; 78002314-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: domed core lightened/raised (TOTAL 16.5->18.0) and S pedimented portico strengthened per S photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
