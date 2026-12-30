---
nrhp_ref: '100005343'
nrhp_refs_all:
- '100005343'
name: Fogelbo House
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 8740 SW Oleson Road
gers_id: 4234be86-5131-49bf-aa92-82edc756ec02
status: finished
publishable: true
held_reason: null
lon: -122.7667897
lat: 45.4565724
eave_height_m: 3.6
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005343
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100005343.py
model_file: models/oregon/washington/models-by-gers/4234be86-5131-49bf-aa92-82edc756ec02.gltf
index: models/oregon/washington/index.yaml
---

# 100005343 — Fogelbo House

8740 SW Oleson Road, Portland, Washington County, Oregon.

Status **finished**. GERS `4234be86-5131-49bf-aa92-82edc756ec02`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005343.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- SUBSTITUTE: NPS Text/Photos PDFs not digitized (stub); Oregon SHPO nomination copy used and labelled

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005343 — Fogelbo House, Portland**

Verdict: publishable
Source: SUBSTITUTE Oregon SHPO nomination copy (NPS Text/Photos PDFs not digitized, stub returned); labelled substitute in metadata/result
Evidence: SUBSTITUTE SHPO nomination copy (NPS PDFs not digitized):1.5st Rustic peeled horizontal log,stone foundation+chimney,thick cedar-shingle roof long rafters,slider/casement,shutters,deck;photo in substitute nomination
Model: eave 3.6 m, total 6.5 m, 1 modelled floor(s), gable roof; GERS 4234be86-5131-49bf-aa92-82edc756ec02; Overture footprint area 141 m2, queue height 6.5, floors None, match score 95.0. Bespoke features in script: porch_front(b,FRONT,0.7,1.8,2.7,4); chimneys(b,1,TOTAL,mat='stone'); band(b,0,0.7,'stone',0.12)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/100005343.py; models/oregon/by-gers/4234be86-5131-49bf-aa92-82edc756ec02/model.gltf; models/oregon/by-gers/4234be86-5131-49bf-aa92-82edc756ec02/metadata.json; render1; render2; 100005343-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: substitute SHPO nomination evidence (labelled substitute; NPS Text/Photos stub); render2 compared side-by-side with photo.
Largest discrepancy fix: substitute: wider deck porch, stone chimney taller, log-wall banding. Regenerated bespoke script (no procedural generator), render3 saved: render3.
