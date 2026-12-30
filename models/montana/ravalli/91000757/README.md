---
nrhp_ref: '91000757'
nrhp_refs_all:
- '91000757'
name: McLaughlin, John, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 105 Main St.
gers_id: 1c8dde06-b9c7-402f-820c-758a634b50cd
status: finished
publishable: true
held_reason: null
lon: -114.09380368
lat: 46.51236892
eave_height_m: 3.45
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000757.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000757.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000757
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 116m2 rect long axis = front-to-rear in rotated grid; main+wing+porch
    composed inside, porch at front end
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000757.py
model_file: models/montana/ravalli/models-by-gers/1c8dde06-b9c7-402f-820c-758a634b50cd.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09380368
  lat: 46.51236892
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ca76741200865cc024134b2597414740b81c548701865cc089aaa97697414740ed74311702865cc04a9fb18a9241474000cf51a200865cc07ac7293a92414740ca76741200865cc024134b2597414740
  bbox:
  - -114.0938776
  - 46.512275
  - -114.0937544
  - 46.5124348
  index_anchor_offset_m: 26.86
---

# 91000757 — McLaughlin, John, House

105 Main St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `1c8dde06-b9c7-402f-820c-758a634b50cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000757.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 116m2 rect long axis = front-to-rear in rotated grid; main+wing+porch composed inside, porch at front end

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000757 McLaughlin, John, House — manual review**

- GERS: `1c8dde06-b9c7-402f-820c-758a634b50cd`  City: Stevensville  Address: 105 Main St.
- Script: `pipeline/manual/91000757.py`  Model: `models/montana/by-gers/1c8dde06-b9c7-402f-820c-758a634b50cd/model.gltf` (70455 bytes, 446 tris, eave 3.45m total 6.85m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/91000757-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/91000757-Photos.pdf`; Photos PDF pp.1,3 (S/E, E)). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: 1st pyramidal cottage T-plan, pyramidal hip main + intersecting hip rear wing, masonite, rubble foundation, 2 chimneys, east central entry flanked 1/1, 1912 full-width hip porch 4 posts solid balustrade, south bay paired, SW enclosed shed porch, NW flat-hip addition
- Photos S/E+E viewed: light walls, pyramidal main, front porch posts/balustrade, south bay

### Iteration (render vs photo)
Render1 hid front porch; render2 az125 front+south: pyramidal main, full-width porch posts, south bay, rear wing vs E/S photos.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 116m2 rect long axis = front-to-rear in rotated grid; main+wing+porch composed inside, porch at front end

### Gaps / inference (labeled)
- Detached 1973 garage/shed outside footprint omitted
- Porch post molding/door carving simplified
- Height: 1st pyramidal main + rear hip from text/photos; Overture height 3.26m approx eave

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **fixed** — publishable; cache text read (`conflation/batch2/cache/91000757-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 116m2 rect fits main+rear wing+porch in rotated grid; publishable
- Largest discrepancies fixed: Solid porch balustrade raised + side balustrades + 4 square posts (was open porch); Porch hip lowered, bay sash narrowed, chimneys slimmed.
- Render3: render3 (az125, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: T-plan rear wing/addition extents inferred inside rect footprint.
- Output: model.gltf 81401 bytes, 522 tris, eave 3.45m total 6.6m; metadata iterations=3, independentReview+gaps recorded.
