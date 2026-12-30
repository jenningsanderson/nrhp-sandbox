---
nrhp_ref: '97000134'
nrhp_refs_all:
- '97000134'
name: Stephens, James B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1825 S.E. 12th St.
gers_id: 44b1bd8d-d188-47a7-b209-db4145beaa90
status: finished
publishable: true
held_reason: null
lon: -122.65396932000002
lat: 45.5096361
eave_height_m: 7.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000134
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
source_script: pipeline/manual/97000134.py
model_file: models/oregon/multnomah/models-by-gers/44b1bd8d-d188-47a7-b209-db4145beaa90.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65396932000002
  lat: 45.5096361
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000857f6cedd8a95ec0e896676f3ac14640bb1f01edd8a95ec02ead86c43dc146409b3c6535dda95ec05d3123bc3dc1464095206d2ddda95ec0addada673ac14640857f6cedd8a95ec0e896676f3ac14640
  bbox:
  - -122.6541265
  - 45.5095949
  - -122.6538651
  - 45.5096975
  index_anchor_offset_m: 2.32
---

# 97000134 — Stephens, James B., House

1825 S.E. 12th St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `44b1bd8d-d188-47a7-b209-db4145beaa90`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000134.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000134 — Stephens, James B., House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Stephens House c1864 Italianate 2st vertical form hip roof overhanging bracketed eaves tall windows lap siding cornerboards brick foundation,cupola/porch removed pre-1923 (photo 1865 cupola;1996 front porch cols),E front
Model: eave 7.0 m, total 8.8 m, 2 modelled floor(s), hip roof; GERS 44b1bd8d-d188-47a7-b209-db4145beaa90; Overture footprint area 230 m2, queue height 7.6, floors 2, match score 82.0. Bespoke features in script: porch_front(b,FRONT,0.85,1.9,3.3,4); band(b,6.6,7.05,'trim',0.18)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/97000134.py; models/oregon/by-gers/44b1bd8d-d188-47a7-b209-db4145beaa90/model.gltf; models/oregon/by-gers/44b1bd8d-d188-47a7-b209-db4145beaa90/metadata.json; render1; render2; 97000134-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: full-width front porch kept, belvedere/cupola box added (1865 + 1996 photos), bracketed eave band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
