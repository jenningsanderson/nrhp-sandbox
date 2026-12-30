---
nrhp_ref: '86002933'
nrhp_refs_all:
- '86002933'
name: O'Brien, William, House
state: montana
county: Madison
county_slug: madison
city: Sheridan
address: 114 E. Poppleton
gers_id: 0201efa5-d48f-4488-9b5f-489ce544e9c5
status: finished
publishable: true
held_reason: null
lon: -112.195053
lat: 45.4545366
eave_height_m: 6.35
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002933.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002933.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002933
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 80m2 rect; composed front block+rear wing+bay inside envelope
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002933.py
model_file: models/montana/madison/models-by-gers/0201efa5-d48f-4488-9b5f-489ce544e9c5.gltf
index: models/montana/madison/index.yaml
anchor:
  lon: -112.195053
  lat: 45.4545366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000317903cc7c0c5cc02a3bfda02eba4640bb48a12c7c0c5cc013471e882cba464015c8ec2c7a0c5cc08f34b8ad2dba46408cf84ecc7a0c5cc076a4face2fba4640317903cc7c0c5cc02a3bfda02eba4640
  bbox:
  - -112.195117
  - 45.454484
  - -112.194957
  - 45.454584
  index_anchor_offset_m: 15.01
---

# 86002933 — O'Brien, William, House

114 E. Poppleton, Sheridan, Madison County, Montana.

Status **finished**. GERS `0201efa5-d48f-4488-9b5f-489ce544e9c5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002933.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 80m2 rect; composed front block+rear wing+bay inside envelope

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002933 O'Brien, William, House — manual review**

- GERS: `0201efa5-d48f-4488-9b5f-489ce544e9c5`  City: Sheridan  Address: 114 E. Poppleton
- Script: `pipeline/manual/86002933.py`  Model: `models/montana/by-gers/0201efa5-d48f-4488-9b5f-489ce544e9c5/model.gltf` (105278 bytes, 688 tris, eave 6.35m total 8.35m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/86002933-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/86002933-Photos.pdf`; Photos PDF pp.1,3,5,7,9 (SW,S,W,NE,SE)). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: Italianate brick hip, 2st square front + 1st hip rear wing, south 3-bay entry east bay, hip entry porch square posts, segmental-arch 1/1 sash stone lintels, west angled bay, rear extension+enclosed porch, east projection, corbeled chimney, rubblestone foundation, standing-seam metal roof
- Photos SW/S/W/NE/SE viewed: red brick, light metal hips, west bay, entry porch, rear wing

### Iteration (render vs photo)
Render1 south/east good, entry posts thin; thickened square posts, render2 az20: 3-bay arched facade, hip roofs, entry porch vs S/SW photos.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 80m2 rect; composed front block+rear wing+bay inside envelope

### Gaps / inference (labeled)
- Contributing NW garage outside footprint, omitted
- Segmental arches/brackets simplified to trim panels
- Height: 2st front + hip from text/photos; Overture height 5.27m approx eave, ridge estimated from photos

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **fixed** — publishable; cache text read (`conflation/batch2/cache/86002933-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 80m2 rect; front square-ish + rear wing compressed inside envelope, address/road fit, not clearly wrong
- Largest discrepancies fixed: Fascia box top removed (read as cream pediment under hip); Front block deepened toward square per text; entry porch realigned to eastern bay (was offset); Sash narrowed/tall, segmental arches slimmed, brick muted.
- Render3: render3 (az20, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: Footprint 80m2 compresses front+rear wing; rear wing depth understated inside envelope.
- Output: model.gltf 101251 bytes, 660 tris, eave 6.35m total 8.2m; metadata iterations=3, independentReview+gaps recorded.
