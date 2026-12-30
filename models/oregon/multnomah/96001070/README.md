---
nrhp_ref: '96001070'
nrhp_refs_all:
- '96001070'
name: Corbett, Elliott R., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1600 S.W. Greenwood Rd.
gers_id: 6c7c8bb7-c66a-402e-8907-33ee0687c40e
status: finished
publishable: true
held_reason: null
lon: -122.6620488
lat: 45.4336952
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001070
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
source_script: pipeline/manual/96001070.py
model_file: models/oregon/multnomah/models-by-gers/6c7c8bb7-c66a-402e-8907-33ee0687c40e.gltf
index: models/oregon/multnomah/index.yaml
---

# 96001070 — Corbett, Elliott R., House

1600 S.W. Greenwood Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `6c7c8bb7-c66a-402e-8907-33ee0687c40e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001070.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001070 — Corbett, Elliott R., House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 2st Colonial Revival rambling 9551sf lap siding gabled asphalt,main facade >115ft N,central full-height bay entrance shed porch brick deck,Palladian window above,S 1st porch full length flat roof rect cols+balustrade,W gabled wing,NE servants wing,photo N+S facades tall brick chimneys
Model: eave 6.6 m, total 9.4 m, 2 modelled floor(s), gable roof; GERS 6c7c8bb7-c66a-402e-8907-33ee0687c40e; Overture footprint area 440 m2, queue height 8.2, floors 2, match score 95.0. Bespoke features in script: porch_front(b,FRONT,0.3,1.8,3.0,2); bay_front(b,FRONT,2,EAVE,0.5,3.4); chimneys(b,3,TOTAL); dormers_front(b,FRONT,3,EAVE,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/96001070.py; models/oregon/by-gers/6c7c8bb7-c66a-402e-8907-33ee0687c40e/model.gltf; models/oregon/by-gers/6c7c8bb7-c66a-402e-8907-33ee0687c40e/metadata.json; render1; render2; 96001070-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: raised roof, larger central bay and entrance porch, taller chimneys. Regenerated bespoke script (no procedural generator), render3 saved: render3.
