---
nrhp_ref: '83004174'
nrhp_refs_all:
- '83004174'
name: Lane County Clerk's Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 740 W. 13th Ave.
gers_id: 30269477-96b5-47af-b67f-535b07362ffd
status: finished
publishable: true
held_reason: null
lon: -123.10370780000001
lat: 44.04488474
eave_height_m: 3.4
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004174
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
source_script: pipeline/manual/83004174.py
model_file: models/oregon/lane/models-by-gers/30269477-96b5-47af-b67f-535b07362ffd.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.10370780000001
  lat: 44.04488474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000b38ef4b3a2c65ec0513e4ee2bd0546405f9099b0a2c65ec0fd1f1620c00546405f002bd1a3c65ec0279fc321c0054640b2fe85d4a3c65ec07bbdfbe3bd054640b38ef4b3a2c65ec0513e4ee2bd054640
  bbox:
  - -123.1037494
  - 44.0448573
  - -123.1036798
  - 44.0449259
  index_anchor_offset_m: 0.93
---

# 83004174 — Lane County Clerk's Building

740 W. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `30269477-96b5-47af-b67f-535b07362ffd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83004174.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83004174 — Lane County Clerk's Building, Eugene**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Lane County Clerk 1853 Classic Revival 1st 16x20ft prostyle pedimented cornice return,white clapboard,front porch 4 square cols,W face,2 windows side,photo SW front+south side
Model: eave 3.4 m, total 4.9 m, 1 modelled floor(s), gable roof; GERS 30269477-96b5-47af-b67f-535b07362ffd; Overture footprint area 42 m2, queue height 3.0142858028411865, floors None, match score 82.5. Bespoke features in script: porch_front(b,FRONT,0.98,1.7,3.25,4); pediment_front(b,FRONT,3.4,4.85,0.98,1.7)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/83004174.py; models/oregon/by-gers/30269477-96b5-47af-b67f-535b07362ffd/model.gltf; models/oregon/by-gers/30269477-96b5-47af-b67f-535b07362ffd/metadata.json; render1; render2; 83004174-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: porch pediment/columns kept, window size reduced toward 16x20ft photo scale. Regenerated bespoke script (no procedural generator), render3 saved: render3.
