---
nrhp_ref: '93001505'
nrhp_refs_all:
- '93001505'
name: First Church of Christ Scientist
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: 1904 Pacifica Ave.
gers_id: 31304873-67a3-41ae-a942-04c8f9d9c27d
status: finished
publishable: true
held_reason: null
lon: -123.1136802
lat: 45.519444879999995
eave_height_m: 5.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001505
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
source_script: pipeline/manual/93001505.py
model_file: models/oregon/washington/models-by-gers/31304873-67a3-41ae-a942-04c8f9d9c27d.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -123.1136802
  lat: 45.519444879999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a7f56d7745c75ec0dfc897ab7ac246400615b07845c75ec0be69faec80c24640dbff5b2448c75ec094ea4ceb80c24640b180ae2248c75ec0b549eaa97ac24640a7f56d7745c75ec0dfc897ab7ac24640
  bbox:
  - -123.1137782
  - 45.5193684
  - -123.1136149
  - 45.5195595
  index_anchor_offset_m: 2.47
---

# 93001505 — First Church of Christ Scientist

1904 Pacifica Ave., Forest Grove, Washington County, Oregon.

Status **finished**. GERS `31304873-67a3-41ae-a942-04c8f9d9c27d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001505.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001505 — First Church of Christ Scientist, Forest Grove**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st Georgian Revival red-brick church,hipped roof,Palladian/arched windows,projecting entrance bay,photo front c.1917-20
Model: eave 5.2 m, total 8.6 m; GERS 31304873-67a3-41ae-a942-04c8f9d9c27d; Overture footprint area 270 m2, queue height 9.0, floors None, match score 55.0. Bespoke script pipeline/manual/93001505.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/93001505.py; models/oregon/by-gers/31304873-67a3-41ae-a942-04c8f9d9c27d/model.gltf; models/oregon/by-gers/31304873-67a3-41ae-a942-04c8f9d9c27d/metadata.json; render1; render2; 93001505-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: hip roof raised (TOTAL 8.6->9.4), Palladian tall arched window band and projecting entrance bay strengthened per front photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
