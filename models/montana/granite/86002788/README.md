---
nrhp_ref: '86002788'
nrhp_refs_all:
- '86002788'
name: Doe, M. E., House
state: montana
county: Granite
county_slug: granite
city: Philipsburg
address: Dearborn and Montgomery Sts.
gers_id: 386bd08d-c8b0-4249-b4f9-3d3d0e56b6b5
status: finished
publishable: true
held_reason: null
lon: -113.29387499999999
lat: 46.32870442857143
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002788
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
source_script: pipeline/manual/86002788.py
model_file: models/montana/granite/models-by-gers/386bd08d-c8b0-4249-b4f9-3d3d0e56b6b5.gltf
index: models/montana/granite/index.yaml
anchor:
  lon: -113.29387499999999
  lat: 46.32870442857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000009bc6f65ad0525cc0bf7e880d162a4740cb4a9352d0525cc0bc9179e40f2a474043e38920ce525cc0bc9179e40f2a47402ba1bb24ce525cc0cdc82077112a4740eacbd24ecd525cc0cdc82077112a4740d2890453cd525cc08ffaeb15162a47409bc6f65ad0525cc0bf7e880d162a4740
  bbox:
  - -113.293967
  - 46.32861
  - -113.293781
  - 46.328799
  index_anchor_offset_m: 19.84
---

# 86002788 — Doe, M. E., House

Dearborn and Montgomery Sts., Philipsburg, Granite County, Montana.

Status **finished**. GERS `386bd08d-c8b0-4249-b4f9-3d3d0e56b6b5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002788.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002788 Doe, M. E., House — manual review**

- GERS: `386bd08d-c8b0-4249-b4f9-3d3d0e56b6b5`  City: Philipsburg
- Script: `pipeline/manual/86002788.py`  Model: `models/montana/by-gers/386bd08d-c8b0-4249-b4f9-3d3d0e56b6b5/model.gltf` (113362 bytes, 746 tris, eave 6.0m total 9.6m)
- Sources viewed: nomination Text PDF (Section 7 / inventory description, pdftotext) + Photos PDF pages rendered pdftoppm and viewed. Photo looking SW + inventory.
- Renders: render1, render2 (z-buffer review render in script; builder painter render had diagonal artifacts)

### Evidence
- Text: square 2st block, 1st conical turret NE, porch wraps 3 sides, multi-gabled, large 1/1 windows, 2 chimneys
- Photo SW: turret+conical cap, wraparound porch, steep gables

### Iteration (render vs photo)
Render1: porch slabs floating S/W/E, turret behind. Fixed: porch N/E/S wrapping turret per photo, thicker posts, azimuth to turret/porch, removed double cross-roof.
Render2 viewed and compared with nomination photo(s) above; largest discrepancies fixed. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 275m2 14.3x20.9 L vs square house; main block 10.5m sq rooted centroid, porch/turret per text

### Gaps / inference (labeled)
- Footprint oversize - see mismatch
- Exact bay rhythm unseen elevations inferred
- Porch ornament simplified to posts/railing

### Independent review 2026-12-24 — FIXED
- Sources re-read/re-viewed: nomination text cache `conflation/batch2/cache/86002788.pdf` + NPS Photos PDF (fetched, pages rendered and viewed) + render2 + script/metadata.
- Single gable -> cross-gabled roof (photo multi-gabled); turret wall 3.4->4.7m with taller cone (apex 8.0) + finial, rising through porch roof; turret windows made tangent; render azimuth changed to turret-foreground matching photo looking SW. Sketch plan (porch E, turret curve S) conflicts text (turret NE) - text kept, conflict labeled in metadata evidence. Footprint oversize caveat unchanged.
- Render3: render3 viewed against photo(s); metadata iterations=3, renders list updated.
