---
nrhp_ref: '96000994'
nrhp_refs_all:
- '96000994'
name: Kress Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 638 5th Ave., SW
gers_id: 7b4c99c8-71b9-401a-aab8-2f07d8efa272
status: finished
publishable: true
held_reason: null
lon: -122.67717226666666
lat: 45.518900699999996
eave_height_m: 19
total_height_m: 20
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000994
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
source_script: pipeline/manual/96000994.py
model_file: models/oregon/multnomah/models-by-gers/7b4c99c8-71b9-401a-aab8-2f07d8efa272.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67717226666666
  lat: 45.518900699999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000f5317ac95aab5ec041e0377469c24640933c32b154ab5ec043be953666c24640174f988b53ab5ec0ff603b736ac2464017df066b52ab5ec0c70dbf9b6ec2464079d44e8358ab5ec0c62f61d971c24640f5317ac95aab5ec041e0377469c24640
  bbox:
  - -122.6774162
  - 45.5187443
  - -122.6769054
  - 45.5190994
  index_anchor_offset_m: 4.3
---

# 96000994 — Kress Building

638 5th Ave., SW, Portland, Multnomah County, Oregon.

Status **finished**. GERS `7b4c99c8-71b9-401a-aab8-2f07d8efa272`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000994.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000994 — Kress Building, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 5st steel-frame cream glazed terra cotta 1928 flat roof,rectangular,1st storefronts recessed entrances plate glass multi-light transoms wood cornice,W 3 entrances+Morrison several,photo SW corner + cornice KRESS
Model: eave 19 m, total 20 m, 5 modelled floor(s), flat roof; GERS 7b4c99c8-71b9-401a-aab8-2f07d8efa272; Overture footprint area 946 m2, queue height 24.3, floors 5, match score 95.0. Bespoke features in script: band(b,4.4,5.0,'trim',0.16); band(b,18.2,19.1,'trim',0.2)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/96000994.py; models/oregon/by-gers/7b4c99c8-71b9-401a-aab8-2f07d8efa272/model.gltf; models/oregon/by-gers/7b4c99c8-71b9-401a-aab8-2f07d8efa272/metadata.json; render1; render2; 96000994-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: stronger terra-cotta cornice band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
