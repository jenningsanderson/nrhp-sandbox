---
nrhp_ref: '86002776'
nrhp_refs_all:
- '86002776'
name: Grandchamp House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 1012 Preston Ave.
gers_id: 421d183d-343d-497d-8cbe-1f19540e9af2
status: finished
publishable: true
held_reason: null
lon: -115.35397484444444
lat: 47.59780122222222
eave_height_m: 3.45
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002776.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002776.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002776
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 153m2 incl porches/addition; composed inside envelope
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002776.py
model_file: models/montana/sanders/models-by-gers/421d183d-343d-497d-8cbe-1f19540e9af2.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.35397484444444
  lat: 47.59780122222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000001631ec30a6d65cc05dc5e23785cc4740695abd1ea7d65cc00f56ad9685cc4740c22ff5f3a6d65cc086b4215a86cc474068ca4e3fa8d65cc0cd32d5dd86cc47409edd1099a8d65cc0803fa14385cc47409e81ec50a8d65cc0270e452685cc4740d307dc04a9d65cc0cfe858ef81cc4740a5ff4014a7d65cc09a4b602981cc47401631ec30a6d65cc05dc5e23785cc4740
  bbox:
  - -115.3540661
  - 47.5976917
  - -115.3538935
  - 47.5978658
  index_anchor_offset_m: 28.91
---

# 86002776 — Grandchamp House

1012 Preston Ave., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `421d183d-343d-497d-8cbe-1f19540e9af2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002776.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 153m2 incl porches/addition; composed inside envelope

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002776 Grandchamp House — manual review**

- GERS: `421d183d-343d-497d-8cbe-1f19540e9af2`  City: Thompson Falls  Address: 1012 Preston Ave.
- Script: `pipeline/manual/86002776.py`  Model: `models/montana/by-gers/421d183d-343d-497d-8cbe-1f19540e9af2/model.gltf` (91982 bytes, 590 tris, eave 3.45m total 6.55m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/86002776-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/86002776-Photos.pdf`; Photos PDF p.1 looking northeast (p.2 caption)). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: wood frame clapboard, concrete foundation, hip asbestos shingles flared eaves, brick stack north, front pier/lattice open porch under roof entrance between 2 large lead-pane double-hung, west bay triple, north slant back porch, east door+3 casements, battered columns full-width porch
- Photo NE viewed: white bungalow, hip roof, front porch columns, side bay

### Iteration (render vs photo)
Render1 porch/bay hidden, eave band slab; walls-only band, render2 az155 z-buffer (painter artifacts): hip flared eaves, west bay, front windows/porch vs NE photo.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 153m2 incl porches/addition; composed inside envelope

### Gaps / inference (labeled)
- Inventory OCR garbled in places; description read with uncertainty labeled
- Lead panes/lattice/exposed rafters simplified; NE garage/shed outside footprint omitted
- Height: 1st bungalow hip + porch from text/photo; Overture height 3.54m approx eave

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **fixed** — publishable; cache text read (`conflation/batch2/cache/86002776-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 153m2 incl porches/addition fits composed house; publishable
- Largest discrepancies fixed: Render3 azimuth flipped to front+west photo view (render2 hid front porch); Lattice uprights, porch deck/steps, flared eave roof-toned, chimneys slimmed.
- Render3: render3 (az335, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: Inventory OCR garbled; fenestration read with uncertainty.
- Output: model.gltf 104084 bytes, 674 tris, eave 3.45m total 6.3m; metadata iterations=3, independentReview+gaps recorded.
