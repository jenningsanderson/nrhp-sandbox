---
nrhp_ref: '95001571'
nrhp_refs_all:
- '95001571'
name: Many Glacier Campground Camptender's Cabin
state: montana
county: Glacier
county_slug: glacier
city: St. Mary
address: Many Glacier, Glacier NP
gers_id: 237d1730-1c52-4673-8395-6892628d1439
status: finished
publishable: true
held_reason: null
lon: -113.67767819999999
lat: 48.79680718
eave_height_m: 2.7
total_height_m: 5.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001571.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001571.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001571
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/95001571.py
model_file: models/montana/glacier/models-by-gers/237d1730-1c52-4673-8395-6892628d1439.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.67767819999999
  lat: 48.79680718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ff8b0c175e6b5cc090920d5afe654840160a229c606b5cc0845a1d4afe6548409359187d606b5cc06747aaeffc6548403b48991e5e6b5cc0798489f5fc654840ff8b0c175e6b5cc090920d5afe654840
  bbox:
  - -113.6777716
  - 48.7967815
  - -113.6776178
  - 48.7968247
  index_anchor_offset_m: 13.33
---

# 95001571 — Many Glacier Campground Camptender's Cabin

Many Glacier, Glacier NP, St. Mary, Glacier County, Montana.

Status **finished**. GERS `237d1730-1c52-4673-8395-6892628d1439`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001571.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**95001571 Many Glacier Campground Camptender's Cabin — manual review**

- GERS: `237d1730-1c52-4673-8395-6892628d1439`  City: St. Mary
- Script: `pipeline/manual/95001571.py`  Model: `models/montana/by-gers/237d1730-1c52-4673-8395-6892628d1439/model.gltf` (74257 bytes, 478 tris, eave 2.7m total 5.15m)
- Sources viewed: nomination Text PDF (Section 7 / inventory description, pdftotext) + Photos PDF pages rendered pdftoppm and viewed. Photos tree-obscured + Sec7 fenestration.
- Renders: render1, render2 (z-buffer review render in script; builder painter render had diagonal artifacts)

### Evidence
- Text: vertical plank/log frame, side gable wood shingle, stone ridge chimney, gable vents, north door offset+ribbon3, south ribbon3, end pairs, stone stoop
- Photos: tree-obscured exterior, kitchen ribbon interior; text primary

### Iteration (render vs photo)
Render1: south view hid door. Fixed: north azimuth door offset+stoop+ribbon3+east pair, stone ridge chimney, log posts.
Render2 viewed and compared with nomination photo(s) above; largest discrepancies fixed. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 11.3x4.8 used as-is; height Overture 4.91 vs model chimney 5.15

### Gaps / inference (labeled)
- Exterior photos obscured - colors inferred rustic brown
- Door offset side within north elevation estimated

### Independent review 2026-12-24 — PASS (minor fix)
- Sources re-read/re-viewed: nomination text cache `conflation/batch2/cache/95001571.pdf` + NPS Photos PDF (fetched, pages rendered and viewed) + render2 + script/metadata.
- Text-primary (exterior photos tree-obscured): north door offset + ribbon3, south ribbon3, end pairs, stone ridge chimney, stoop all verified vs Sec7. Minor: white screen door per text, gable vents enlarged/offset to read, vertical plank battens north wall.
- Render3: render3 viewed against photo(s); metadata iterations=3, renders list updated.
