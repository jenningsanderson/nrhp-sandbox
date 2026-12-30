---
nrhp_ref: '85001351'
nrhp_refs_all:
- '85001351'
name: Johnson Hall
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: E. 13th between University and Kincaid Sts.
gers_id: 8a79b5d4-c954-45db-b8ac-bb4a0707ad28
status: finished
publishable: true
held_reason: null
lon: -123.0757949
lat: 44.0451794
eave_height_m: 9.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001351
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
source_script: pipeline/manual/85001351.py
model_file: models/oregon/lane/models-by-gers/8a79b5d4-c954-45db-b8ac-bb4a0707ad28.gltf
index: models/oregon/lane/index.yaml
---

# 85001351 — Johnson Hall

E. 13th between University and Kincaid Sts., Eugene, Lane County, Oregon.

Status **finished**. GERS `8a79b5d4-c954-45db-b8ac-bb4a0707ad28`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001351.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85001351 — Johnson Hall, Eugene**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Johnson Hall 1915 American Renaissance RC brick veneer terra cotta,2st+basement,N 2st portico concrete/terra-cotta columns,four-directional pitch roof central skylight,flat marquee S entry,photo NW portico 6 cols awnings
Model: eave 9.2 m, total 10.6 m, 2 modelled floor(s), hip roof; GERS 8a79b5d4-c954-45db-b8ac-bb4a0707ad28; Overture footprint area 836 m2, queue height 10.54957389831543, floors None, match score 95.0. Bespoke features in script: columns_front(b,FRONT,6,8.6,2.6,0.95); band(b,8.7,9.3,'trim',0.16); pediment_front(b,FRONT,9.3,10.4,0.92,2.4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/85001351.py; models/oregon/by-gers/8a79b5d4-c954-45db-b8ac-bb4a0707ad28/model.gltf; models/oregon/by-gers/8a79b5d4-c954-45db-b8ac-bb4a0707ad28/metadata.json; render1; render2; 85001351-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: portico columns widened (width_frac .95->.62 of shorter front, deeper) to match 6-col N portico. Regenerated bespoke script (no procedural generator), render3 saved: render3.
