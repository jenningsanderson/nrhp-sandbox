---
nrhp_ref: '02001017'
nrhp_refs_all:
- '02001017'
name: Armstrong, Alfred J. and Georgia A., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 509 NW Prescott St.
gers_id: aa8822ad-b2cb-4421-b828-ab663fbc7198
status: finished
publishable: true
held_reason: null
lon: -122.66028382666667
lat: 45.555740779999994
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001017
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
source_script: pipeline/manual/02001017.py
model_file: models/oregon/multnomah/models-by-gers/aa8822ad-b2cb-4421-b828-ab663fbc7198.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66028382666667
  lat: 45.555740779999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000009de62ed340aa5ec01280249122c74640c765dcd440aa5ec023b7cb2324c74640790a140c42aa5ec06578472124c74640790a140c42aa5ec05940571124c746400db045c142aa5ec02fc1a90f24c746404350dac042aa5ec0293284ad23c7464013fa4fed42aa5ec09472adac23c74640b4da0dec42aa5ec04809b07e22c7464043c3071b43aa5ec0b349d97d22c746404fe4ee1843aa5ec0607fc81121c746407f2370da42aa5ec0607fc81121c746408a4457d842aa5ec0c6c03a8e1fc74640d36fbac040aa5ec0433e43931fc74640266e15c440aa5ec01280249122c746409de62ed340aa5ec01280249122c74640
  bbox:
  - -122.6603458
  - 45.5556505
  - -122.6602022
  - 45.5557904
  index_anchor_offset_m: 2.59
---

# 02001017 — Armstrong, Alfred J. and Georgia A., House

509 NW Prescott St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `aa8822ad-b2cb-4421-b828-ab663fbc7198`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001017.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001017 — Armstrong, Alfred J. and Georgia A., House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 1.5st Queen Anne 1894-95 parged brick foundation,drop+cut-shingle siding,square SE corner tower,hipped roof projecting gables,S face,photo wraparound porch tower pyramidal cap
Model: eave 5.6 m, total 8.6 m, 2 modelled floor(s), hip roof; GERS aa8822ad-b2cb-4421-b828-ab663fbc7198; Overture footprint area 158 m2, queue height 9.1, floors 2, match score 95.0. Bespoke features in script: tower_corner(b,FRONT,1,3.0,7.4,2.4); porch_front(b,FRONT,0.8,1.9,2.9,5); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,1,TOTAL-0.6)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/02001017.py; models/oregon/by-gers/aa8822ad-b2cb-4421-b828-ab663fbc7198/model.gltf; models/oregon/by-gers/aa8822ad-b2cb-4421-b828-ab663fbc7198/metadata.json; render1; render2; 02001017-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: taller SE tower with steeper pyramidal cap, wider wraparound porch. Regenerated bespoke script (no procedural generator), render3 saved: render3.
