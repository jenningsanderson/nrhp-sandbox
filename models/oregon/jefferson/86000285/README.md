---
nrhp_ref: '86000285'
nrhp_refs_all:
- '86000285'
name: Oregon Trunk Passenger and Freight Station
state: oregon
county: Jefferson
county_slug: jefferson
city: Metolius
address: Washington St. at the foot of Sixth St.
gers_id: a918b34b-761e-4a80-9cdd-1496a5815291
status: finished
publishable: true
held_reason: null
lon: -121.17876229999999
lat: 44.58744118
eave_height_m: 4.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000285
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86000285.py
model_file: models/oregon/jefferson/models-by-gers/a918b34b-761e-4a80-9cdd-1496a5815291.gltf
index: models/oregon/jefferson/index.yaml
anchor:
  lon: -121.17876229999999
  lat: 44.58744118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000982dfe5b6e4b5ec02799e667344b46409d121093704b5ec0a36cdb41364b4640be94cb90744b5ec0a20106932c4b4640ef4f4e59724b5ec0916e3ab82a4b4640982dfe5b6e4b5ec02799e667344b4640
  bbox:
  - -121.1789896
  - 44.5872412
  - -121.1786108
  - 44.5875933
  index_anchor_offset_m: 4.0
---

# 86000285 — Oregon Trunk Passenger and Freight Station

Washington St. at the foot of Sixth St., Metolius, Jefferson County, Oregon.

Status **finished**. GERS `a918b34b-761e-4a80-9cdd-1496a5815291`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000285.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000285 — Oregon Trunk Passenger and Freight Station, Metolius**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st wood frame 30x115ft shiplap+vertical base,shingle hipped roof broad eaves,2 brick chimneys,sliding freight doors S,4/4 windows,shallow telegraph bay W,photo long elevations
Model: eave 4.2 m, total 7.6 m; GERS a918b34b-761e-4a80-9cdd-1496a5815291; Overture footprint area 474 m2, queue height None, floors None, match score 55.0. Bespoke features in script: porch_front(b,FRONT,0.85,1.6,3.0,6);chimneys(b,2,TOTAL);bay_front(b,FRONT,1,EAVE,0.82,2.4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/86000285.py; models/oregon/by-gers/a918b34b-761e-4a80-9cdd-1496a5815291/model.gltf; models/oregon/by-gers/a918b34b-761e-4a80-9cdd-1496a5815291/metadata.json; render1; render2; 86000285-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: hip roof steepened (EAVE 4.2->4.6, TOTAL 7.6->9.2) and non-historic porch canopy removed; string-course band added. Script pipeline/manual/86000285.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
