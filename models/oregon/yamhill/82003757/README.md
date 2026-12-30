---
nrhp_ref: '82003757'
nrhp_refs_all:
- '82003757'
name: Travelers Home
state: oregon
county: Yamhill
county_slug: yamhill
city: Sheridan
address: 147 NE Yamhill St.
gers_id: 6edfeedf-a547-4fd1-9fdb-47de1873956b
status: finished
publishable: true
held_reason: null
lon: -123.39430657272727
lat: 45.1005544
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003757.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003757.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003757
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
source_script: pipeline/manual/82003757.py
model_file: models/oregon/yamhill/models-by-gers/6edfeedf-a547-4fd1-9fdb-47de1873956b.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.39430657272727
  lat: 45.1005544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000002849d74c3ed95ec0a643a7e7dd8c46406495d2333dd95ec0f43c13f5dd8c4640c9b9032b3dd95ec0007b3b78dc8c4640e837a7ed3ad95ec006ae3c92dc8c464029102cfd3ad95ec03aa1212ddf8c4640bee9a7493ad95ec00b1d8535df8c4640ca2198593ad95ec0f24410e7e18c46401d03b2d73bd95ec0bc8d72d5e18c4640f988f3cb3bd95ec0764309e9df8c4640b603bf573ed95ec08852d6cadf8c46402849d74c3ed95ec0a643a7e7dd8c4640
  bbox:
  - -123.3944301
  - 45.1004782
  - -123.3941826
  - 45.100644
  index_anchor_offset_m: 1.1
---

# 82003757 — Travelers Home

147 NE Yamhill St., Sheridan, Yamhill County, Oregon.

Status **finished**. GERS `6edfeedf-a547-4fd1-9fdb-47de1873956b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003757.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003757 — Travelers Home, Sheridan**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Italian Villa/Queen Anne shiplap low hipped roof boxed eaves,central facade gable patterned shingle sunburst,3-bay S facade central porch+upper deck door,rear 1st lean-to,photo S/W
Model: eave 6.6 m, total 9.2 m; GERS 6edfeedf-a547-4fd1-9fdb-47de1873956b; Overture footprint area 212 m2, queue height 3.3260915279388428, floors None, match score 79.9. Bespoke features in script: porch_front(b,FRONT,0.4,1.7,3.4,4);pediment_front(b,FRONT,EAVE,TOTAL,0.36,0.4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/82003757.py; models/oregon/by-gers/6edfeedf-a547-4fd1-9fdb-47de1873956b/model.gltf; models/oregon/by-gers/6edfeedf-a547-4fd1-9fdb-47de1873956b/metadata.json; render1; render2; 82003757-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: detached floating pediment triangle removed; central porch widened with upper balcony deck per S photo. Script pipeline/manual/82003757.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
