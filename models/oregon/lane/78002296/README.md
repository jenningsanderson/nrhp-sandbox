---
nrhp_ref: '78002296'
nrhp_refs_all:
- '78002296'
name: Heceta Head Lighthouse and Keepers Quarters
state: oregon
county: Lane
county_slug: lane
city: Florence
address: N of Florence on U.S. 101
gers_id: 05422a50-12ee-4dfe-9000-066698eff10c
status: finished
publishable: true
held_reason: null
lon: -124.12820852631579
lat: 44.137422021052636
eave_height_m: 12.8
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002296
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002296.py
model_file: models/oregon/lane/models-by-gers/05422a50-12ee-4dfe-9000-066698eff10c.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -124.12820852631579
  lat: 44.137422021052636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000f72b538234085fc0ad58b219961146409e11007734085fc0ad58b219961146402754cb3134085fc0bfc3a34396114640518e5dfd33085fc03c9dd09096114640577c43e133085fc06baba3f49611464021dcaee133085fc065d4c62297114640eb3b1ae233085fc06b35da6097114640456d76ff33085fc00684d6c3971146407a52263534085fc059de550f98114640bb6fc67a34085fc041ca993798114640446adac534085fc0ac0ac33698114640bb270f0b35085fc09a9fd10c9811464091ed7c3f35085fc01ec6a4bf971146408bff965b35085fc0eeb7d15b97114640f73fc05a35085fc0ee2d9bef961146409d0e643d35085fc054df9e8c961146406829b40735085fc001851f4196114640260c14c234085fc01899db1896114640f72b538234085fc0ad58b21996114640
  bbox:
  - -124.1282567
  - 44.1373931
  - -124.1281665
  - 44.1374578
  index_anchor_offset_m: 0.73
---

# 78002296 — Heceta Head Lighthouse and Keepers Quarters

N of Florence on U.S. 101, Florence, Lane County, Oregon.

Status **finished**. GERS `05422a50-12ee-4dfe-9000-066698eff10c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002296.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002296 — Heceta Head Lighthouse and Keepers Quarters, Florence**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: conical stuccoed brick tower 42ft to lantern floor,24.5ft base diameter,sandstone trim,16-sided glazed lantern 3 tiers,iron railing,photo distant tower; keepers quarters separate not in footprint
Model: eave 12.8 m, total 17.0 m; GERS 05422a50-12ee-4dfe-9000-066698eff10c; Overture footprint area 41 m2, queue height 17.0, floors None, match score 58.4. Bespoke script pipeline/manual/78002296.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/78002296.py; models/oregon/by-gers/05422a50-12ee-4dfe-9000-066698eff10c/model.gltf; models/oregon/by-gers/05422a50-12ee-4dfe-9000-066698eff10c/metadata.json; render1; render2; 78002296-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: conical tower taper (stacked rings 24.5ft base to lantern), gallery ring and watchroom windows added per photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
