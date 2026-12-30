---
nrhp_ref: '82003746'
nrhp_refs_all:
- '82003746'
name: Waldo Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 431--433 SW 2nd Ave.
gers_id: 9385250b-041c-4071-82be-884e94b2021a
status: finished
publishable: true
held_reason: null
lon: -122.67399135714287
lat: 45.5195355
eave_height_m: 13.8
total_height_m: 14.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003746.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003746.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003746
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
source_script: pipeline/manual/82003746.py
model_file: models/oregon/multnomah/models-by-gers/9385250b-041c-4071-82be-884e94b2021a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67399135714287
  lat: 45.5195355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000d83f999020ab5ec04148163081c246403a94a12a26ab5ec03f0e942584c24640b07c4c5a27ab5ec0b3c178bc7fc246404e2844c021ab5ec0b4fbfac67cc246401355aea621ab5ec0d2ccee247dc24640723271ab20ab5ec07d7a6ccb80c24640d83f999020ab5ec04148163081c24640
  bbox:
  - -122.6742769
  - 45.5194329
  - -122.6738626
  - 45.5196578
  index_anchor_offset_m: 6.37
---

# 82003746 — Waldo Block

431--433 SW 2nd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9385250b-041c-4071-82be-884e94b2021a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003746.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003746 — Waldo Block, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Waldo Block 1886 3st 95x100ft brick cast-iron,storefronts+upper entry Washington St,arched upper windows,bracketed cornice,photo historic Washington St SE corner (building at right,arched bays)
Model: eave 13.8 m, total 14.7 m, 3 modelled floor(s), flat roof; GERS 9385250b-041c-4071-82be-884e94b2021a; Overture footprint area 456 m2, queue height 15.3, floors 3, match score 95.0. Bespoke features in script: band(b,4.4,4.9,'trim',0.16); band(b,13.0,13.9,'trim',0.2)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/82003746.py; models/oregon/by-gers/9385250b-041c-4071-82be-884e94b2021a/model.gltf; models/oregon/by-gers/9385250b-041c-4071-82be-884e94b2021a/metadata.json; render1; render2; 82003746-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: bracketed cornice strengthened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
