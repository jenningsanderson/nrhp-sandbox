---
nrhp_ref: '78002326'
nrhp_refs_all:
- '78002326'
name: The Dalles Civic Auditorium
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: E. 4th and Federal Sts.
gers_id: 18291b6e-06aa-4ccb-8353-ea7f4446eb7c
status: finished
publishable: true
held_reason: null
lon: -121.18212691666668
lat: 45.599808016666664
eave_height_m: 10.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002326
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002326.py
model_file: models/oregon/wasco/models-by-gers/18291b6e-06aa-4ccb-8353-ea7f4446eb7c.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.18212691666668
  lat: 45.599808016666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000078a7f1c1a14b5ec095fa0d6ec6cc4640a93ddb59aa4b5ec05baf8e88cecc4640fae70e07ae4b5ec0b8fe02e6c6cc46404e2b8540ae4b5ec029bae46ec6cc46401c959ba8a54b5ec063056454becc464078a7f1c1a14b5ec095fa0d6ec6cc4640
  bbox:
  - -121.1825105
  - 45.5995584
  - -121.1817479
  - 45.6000529
  index_anchor_offset_m: 0.31
---

# 78002326 — The Dalles Civic Auditorium

E. 4th and Federal Sts., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `18291b6e-06aa-4ccb-8353-ea7f4446eb7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002326.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002326 — The Dalles Civic Auditorium, The Dalles**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Dalles Civic Auditorium 1921 Neo-Classical buff-yellow pressed brick limestone,150ft S facade central columnated section 8 strip pilasters entablature triangular pediment circular 9-panel window,mansard roof,paired attic windows,photo S elevation
Model: eave 10.2 m, total 12.6 m, 2 modelled floor(s), hip roof; GERS 18291b6e-06aa-4ccb-8353-ea7f4446eb7c; Overture footprint area 1634 m2, queue height 11.12547492980957, floors None, match score 95.0. Bespoke features in script: columns_front(b,FRONT,8,9.6,0.7,0.42); pediment_front(b,FRONT,10.2,12.6,0.42,0.6); band(b,9.7,10.25,'trim',0.16)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/78002326.py; models/oregon/by-gers/18291b6e-06aa-4ccb-8353-ea7f4446eb7c/model.gltf; models/oregon/by-gers/18291b6e-06aa-4ccb-8353-ea7f4446eb7c/metadata.json; render1; render2; 78002326-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: central pediment/columns enlarged toward 150ft S facade photo; mansard-like steepened hip. Regenerated bespoke script (no procedural generator), render3 saved: render3.
