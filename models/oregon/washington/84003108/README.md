---
nrhp_ref: '84003108'
nrhp_refs_all:
- '84003108'
name: Linklater, Zula, House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 230 NE 2nd Ave.
gers_id: c69e01ca-9080-491c-b0b3-4da7151ac093
status: finished
publishable: true
held_reason: null
lon: -122.9875725
lat: 45.52440398181818
eave_height_m: 6.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003108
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
source_script: pipeline/manual/84003108.py
model_file: models/oregon/washington/models-by-gers/c69e01ca-9080-491c-b0b3-4da7151ac093.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.9875725
  lat: 45.52440398181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000027f8a6e933bf5ec0545b45da21c34640672618ce35bf5ec0545b45da21c34640672618ce35bf5ec0d931642b1ec346402c561eee34bf5ec0d931642b1ec346402c561eee34bf5ec074e2bc491dc3464027f8a6e933bf5ec074e2bc491dc3464027f8a6e933bf5ec09d137b681fc34640093ebc9d33bf5ec09d137b681fc34640093ebc9d33bf5ec03143e38920c3464027f8a6e933bf5ec03143e38920c3464027f8a6e933bf5ec0545b45da21c34640
  bbox:
  - -122.987659
  - 45.5243313
  - -122.9875254
  - 45.5244706
  index_anchor_offset_m: 1.85
---

# 84003108 — Linklater, Zula, House

230 NE 2nd Ave., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `c69e01ca-9080-491c-b0b3-4da7151ac093`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003108.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003108 — Linklater, Zula, House, Hillsboro**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Linklater House 1923 Mediterranean concrete 2st main 38x26ft+2st S wing 11x9ft,stucco/concrete,low hip roof,front patio,W facade grouped multi-light windows central French doors small entry hood,photo W front (1983) +1923
Model: eave 6.4 m, total 7.8 m, 2 modelled floor(s), hip roof; GERS c69e01ca-9080-491c-b0b3-4da7151ac093; Overture footprint area 133 m2, queue height 6.6, floors None, match score 84.1. Bespoke features in script: porch_front(b,FRONT,0.34,1.4,3.0,2); chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/84003108.py; models/oregon/by-gers/c69e01ca-9080-491c-b0b3-4da7151ac093/model.gltf; models/oregon/by-gers/c69e01ca-9080-491c-b0b3-4da7151ac093/metadata.json; render1; render2; 84003108-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: mission parapet crest added (photo 2), entry hood enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3.
