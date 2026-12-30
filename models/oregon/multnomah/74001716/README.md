---
nrhp_ref: '74001716'
nrhp_refs_all:
- '74001716'
name: Bybee-Howell House
state: oregon
county: Multnomah
county_slug: multnomah
city: Sauvie Island
address: Off Sauvie Island Rd.
gers_id: 552f881f-d88c-4229-bdc6-545a0542b73e
status: finished
publishable: true
held_reason: null
lon: -122.81886019999999
lat: 45.64137214
eave_height_m: 6.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001716.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001716.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001716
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
source_script: pipeline/manual/74001716.py
model_file: models/oregon/multnomah/models-by-gers/552f881f-d88c-4229-bdc6-545a0542b73e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.81886019999999
  lat: 45.64137214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000e83baefc68b45ec060a4614216d246405ba43fea65b45ec0233ec10f18d246409cd54c0867b45ec069de16d11bd24640f3cc261b6ab45ec0a544b7031ad24640e83baefc68b45ec060a4614216d24640
  bbox:
  - -122.8189762
  - 45.6413043
  - -122.8187204
  - 45.6414739
  index_anchor_offset_m: 2.09
---

# 74001716 — Bybee-Howell House

Off Sauvie Island Rd., Sauvie Island, Multnomah County, Oregon.

Status **finished**. GERS `552f881f-d88c-4229-bdc6-545a0542b73e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001716.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001716 — Bybee-Howell House, Sauvie Island**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 1856 Classic Revival 2st white clapboard,low gable,2 brick chimneys,SE facade photo:5-bay front,side 1st porch/balcony with railing,6/6 sash,pedimented gable ends
Model: eave 6.4 m, total 8.4 m, 2 modelled floor(s), gable roof; GERS 552f881f-d88c-4229-bdc6-545a0542b73e; Overture footprint area 219 m2, queue height 6.6, floors None, match score 95.0. Bespoke features in script: porch_front(b,FRONT,0.55,1.8,3.0,4); chimneys(b,2,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/74001716.py; models/oregon/by-gers/552f881f-d88c-4229-bdc6-545a0542b73e/model.gltf; models/oregon/by-gers/552f881f-d88c-4229-bdc6-545a0542b73e/metadata.json; render1; render2; 74001716-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: added upper balcony/railing over porch and belt cornice; chimneys already 2. Regenerated bespoke script (no procedural generator), render3 saved: render3.
