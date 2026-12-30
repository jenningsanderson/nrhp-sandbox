---
nrhp_ref: '14001159'
nrhp_refs_all:
- '14001159'
name: Look-Out on Cape Foulweather, The
state: oregon
county: Lincoln
county_slug: lincoln
city: Otter Rock
address: 4905 Otter Crest Loop
gers_id: 98b90bdf-6dff-424c-bd1f-290b08f0bc2c
status: finished
publishable: true
held_reason: null
lon: -124.06667868571428
lat: 44.760501257142856
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001159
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
source_script: pipeline/manual/14001159.py
model_file: models/oregon/lincoln/models-by-gers/98b90bdf-6dff-424c-bd1f-290b08f0bc2c.gltf
index: models/oregon/lincoln/index.yaml
anchor:
  lon: -124.06667868571428
  lat: 44.760501257142856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000006c9ed96443045fc0a325ea60586146405afc016a45045fc06c34ca445b6146407d2b6dcc46045fc07fedaa515961464066ad574744045fc063fa14b6556146401913acbb43045fc003d8367b566146404233993b44045fc056bcec32576146406c9ed96443045fc0a325ea6058614640
  bbox:
  - -124.0668212
  - 44.7604282
  - -124.0666134
  - 44.7605978
  index_anchor_offset_m: 3.95
---

# 14001159 — Look-Out on Cape Foulweather, The

4905 Otter Crest Loop, Otter Rock, Lincoln County, Oregon.

Status **finished**. GERS `98b90bdf-6dff-424c-bd1f-290b08f0bc2c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14001159.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14001159 — Look-Out on Cape Foulweather, The, Otter Rock**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Look-Out Cape Foulweather 1937 Minimal Traditional front-gabled bi-level 2 concrete volumes stepped rear,metal-shingle gable roofs eave-less,center entrance off-center gabled bay stone chimney front,embedded photos white walls red metal roof grey gable
Model: eave 4.6 m, total 6.8 m, 1 modelled floor(s), gable roof; GERS 98b90bdf-6dff-424c-bd1f-290b08f0bc2c; Overture footprint area 143 m2, queue height 5.16693639755249, floors None, match score 82.2. Bespoke features in script: bay_front(b,FRONT,1,EAVE,0.68,3.2); chimneys(b,1,TOTAL+0.4,mat='stone')
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/14001159.py; models/oregon/by-gers/98b90bdf-6dff-424c-bd1f-290b08f0bc2c/model.gltf; models/oregon/by-gers/98b90bdf-6dff-424c-bd1f-290b08f0bc2c/metadata.json; render1; render2; 14001159-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: windows reduced, gabled bay narrowed, stone chimney taller per embedded photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
