---
nrhp_ref: '82003743'
nrhp_refs_all:
- '82003743'
name: Henry, C. K., Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 309 SW 4th Ave.
gers_id: 927fd2ea-7950-4075-bf9d-2fa6864e0c30
status: finished
publishable: true
held_reason: null
lon: -122.67556579999999
lat: 45.52108177142857
eave_height_m: 21.5
total_height_m: 22.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003743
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
source_script: pipeline/manual/82003743.py
model_file: models/oregon/multnomah/models-by-gers/927fd2ea-7950-4075-bf9d-2fa6864e0c30.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67556579999999
  lat: 45.52108177142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000a9d903ad40ab5ec0b2d3b430b0c2464095c61e903aab5ec01ff23bf2acc246408330b77b39ab5ec06af3a4f1b0c246401f6ee23f38ab5ec0df2b0483b5c246401d4b69473bab5ec0c0de0e1eb7c24640fee0325d3eab5ec0dd4da6c0b8c24640a9d903ad40ab5ec0b2d3b430b0c24640
  bbox:
  - -122.6758225
  - 45.5209029
  - -122.6753082
  - 45.5212632
  index_anchor_offset_m: 1.51
---

# 82003743 — Henry, C. K., Building

309 SW 4th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `927fd2ea-7950-4075-bf9d-2fa6864e0c30`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003743.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003743 — Henry, C. K., Building, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Henry Building 1909 Chicago School 6st 100x100ft brick,central light court from 2nd,E 4th Ave+N Oak facades,storefront base,terra-cotta ornament bands,photo corner E/N elevations
Model: eave 21.5 m, total 22.4 m, 6 modelled floor(s), flat roof; GERS 927fd2ea-7950-4075-bf9d-2fa6864e0c30; Overture footprint area 967 m2, queue height 23.3, floors 6, match score 86.3. Bespoke features in script: band(b,4.4,5.0,'trim',0.15); band(b,20.6,21.6,'trim',0.2)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/82003743.py; models/oregon/by-gers/927fd2ea-7950-4075-bf9d-2fa6864e0c30/model.gltf; models/oregon/by-gers/927fd2ea-7950-4075-bf9d-2fa6864e0c30/metadata.json; render1; render2; 82003743-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: storefront base and cornice bands strengthened (Chicago School piers). Regenerated bespoke script (no procedural generator), render3 saved: render3.
