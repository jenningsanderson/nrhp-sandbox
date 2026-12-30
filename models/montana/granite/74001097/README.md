---
nrhp_ref: '74001097'
nrhp_refs_all:
- '74001097'
name: Superintendent's House
state: montana
county: Granite
county_slug: granite
city: Philipsburg
address: E of Philipsburg in Deerlodge National Forest
gers_id: 35037030-74ca-4a59-81e2-208dd7d9080b
status: finished
publishable: true
held_reason: null
lon: -113.24653880000001
lat: 46.3169396
eave_height_m: 5.6
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001097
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
source_script: pipeline/manual/74001097.py
model_file: models/montana/granite/models-by-gers/35037030-74ca-4a59-81e2-208dd7d9080b.gltf
index: models/montana/granite/index.yaml
anchor:
  lon: -113.24653880000001
  lat: 46.3169396
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t3/phase1.json
  footprint_wkb_hex: 010300000001000000050000007c0e2c47c84f5cc0b5dfda899228474047e7fc14c74f5cc06f9ba9108f28474071c806d2c54f5cc0c8b260e28f284740be310400c74f5cc00ef7915b932847407c0e2c47c84f5cc0b5dfda8992284740
  bbox:
  - -113.246599
  - 46.316866
  - -113.246449
  - 46.316997
  index_anchor_offset_m: 15.17
---

# 74001097 — Superintendent's House

E of Philipsburg in Deerlodge National Forest, Philipsburg, Granite County, Montana.

Status **finished**. GERS `35037030-74ca-4a59-81e2-208dd7d9080b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001097.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001097 Superintendent's House — manual review**

- GERS: `35037030-74ca-4a59-81e2-208dd7d9080b`  City: Philipsburg
- Script: `pipeline/manual/74001097.py`  Model: `models/montana/by-gers/35037030-74ca-4a59-81e2-208dd7d9080b/model.gltf` (71567 bytes, 454 tris, eave 5.6m total 9.7m)
- Sources viewed: nomination Text PDF (Section 7 / inventory description, pdftotext) + Photos PDF pages rendered pdftoppm and viewed. Photo looking NW + text 32x42ft.
- Renders: render1, render2 (z-buffer review render in script; builder painter render had diagonal artifacts)

### Evidence
- Text: 32x42ft granite, 37deg wood-shingle gable, brick eyebrow trim, 2 west dormers, half-circle N gable, narrow S gable, brick chimney
- Photo NW: stone, tall arched gable-end windows, steep roof

### Iteration (render vs photo)
Render1: hip-like roof, dormers hidden, arch fan artifacts. Fixed: true steep gable, west-front azimuth showing 2 dormers+entry, brick eyebrow trim boxes, gable-end tall windows.
Render2 viewed and compared with nomination photo(s) above; largest discrepancies fixed. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 13x6.5m vs text 12.8x9.8m; width scaled toward text (9.0m), orientation/centroid rooted

### Gaps / inference (labeled)
- Dormer exact form simplified
- Window count side elevations inferred from plan rooms

### Independent review 2026-12-24 — FIXED
- Sources re-read/re-viewed: nomination text cache `conflation/batch2/cache/74001097.pdf` + NPS Photos PDF (fetched, pages rendered and viewed) + render2 + script/metadata.
- Gable-end windows were swapped vs footprint axis (e1=SE, e3=NW): half-circle moved to NW/north end, narrow window to SE/south end per text. Flat dormer boxes -> larger gabled dormers cutting eave, lowered toward wall plane (photo dormer).
- Render3: render3 viewed against photo(s); metadata iterations=3, renders list updated.
