---
nrhp_ref: '86002790'
nrhp_refs_all:
- '86002790'
name: Anderson Lumber Company
state: montana
county: Granite
county_slug: granite
city: Philipsburg
address: Roughly bounded by Brown, First, and Holland Sts.
gers_id: 3c849a20-a849-4127-857e-4952de923809
status: finished
publishable: true
held_reason: null
lon: -113.30103471428572
lat: 46.33371657142857
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002790.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002790.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002790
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
source_script: pipeline/manual/86002790.py
model_file: models/montana/granite/models-by-gers/3c849a20-a849-4127-857e-4952de923809.gltf
index: models/montana/granite/index.yaml
anchor:
  lon: -113.30103471428572
  lat: 46.33371657142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000700000083a6255646535cc0847ea65eb72a47409be8f35146535cc067994528b62a4740c1745ab741535cc079043752b62a4740a9328cbb41535cc02b33a5f5b72a4740a227655243535cc08a3bdee4b72a4740ba69334e43535cc0c66d3480b72a474083a6255646535cc0847ea65eb72a4740
  bbox:
  - -113.301168
  - 46.333684
  - -113.300886
  - 46.333739
  index_anchor_offset_m: 13.22
---

# 86002790 — Anderson Lumber Company

Roughly bounded by Brown, First, and Holland Sts., Philipsburg, Granite County, Montana.

Status **finished**. GERS `3c849a20-a849-4127-857e-4952de923809`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002790.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002790 Anderson Lumber Company — manual review**

- GERS: `3c849a20-a849-4127-857e-4952de923809`  City: Philipsburg
- Script: `pipeline/manual/86002790.py`  Model: `models/montana/by-gers/3c849a20-a849-4127-857e-4952de923809/model.gltf` (69546 bytes, 436 tris, eave 3.6m total 7.4m)
- Sources viewed: nomination Text PDF (Section 7 / inventory description, pdftotext) + Photos PDF pages rendered pdftoppm and viewed. Photo looking NE + inventory #3/#4.
- Renders: render1, render2 (z-buffer review render in script; builder painter render had diagonal artifacts)

### Evidence
- Text #3 house 1.5st porch/dormer/central chimney + #4 connected 2st board-batten barn
- Photo looking NE: east gable 2 windows, porch, long barn west

### Iteration (render vs photo)
Render1: barn dark-blue accent, porch invisible. Fixed: board-batten brown barn, porch deck/posts/railing, dormer, house east gable 2 windows.
Render2 viewed and compared with nomination photo(s) above; largest discrepancies fixed. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint is combined house+barn 21.7x6.1m; modeled as connected massing, flagged complex

### Gaps / inference (labeled)
- Complex: #1,#2,#5 outside matched footprint not modeled
- Colors from B&W photo/text materials only, palette inferred
- Porch ornament simplified

### Independent review 2026-12-24 — FIXED
- Sources re-read/re-viewed: nomination text cache `conflation/batch2/cache/86002790.pdf` + NPS Photos PDF (fetched, pages rendered and viewed) + render2 + script/metadata.
- House ridge was E-W with porch on south long side; photo (looking NE) + sketch plan show ridge N-S, full-width porch across south gable end, side wall 2 windows. Rotated ridge, porch to gable end, dormer to west slope, chimney to north ridge + south-peak flue, barn lowered (eave 5.2->4.4, ridge 7.4->6.3). Complex/footprint caveats unchanged.
- Render3: render3 viewed against photo(s); metadata iterations=3, renders list updated.
