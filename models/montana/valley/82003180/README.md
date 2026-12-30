---
nrhp_ref: '82003180'
nrhp_refs_all:
- '82003180'
name: Sargent, Charles C., House
state: montana
county: Valley
county_slug: valley
city: Nashua
address: 615 Front St.
gers_id: 47a586be-b34e-4f6a-ae5e-6382b05cd627
status: finished
publishable: true
held_reason: null
lon: -106.35533920588236
lat: 48.13214019411765
eave_height_m: 4.55
total_height_m: 8.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003180
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 206m2 stepped vs 31x42ft (121m2) excl porches; shape incl porches/bay
    plausible, not clearly wrong
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003180.py
model_file: models/montana/valley/models-by-gers/47a586be-b34e-4f6a-ae5e-6382b05cd627.gltf
index: models/montana/valley/index.yaml
anchor:
  lon: -106.35533920588236
  lat: 48.13214019411765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000001100000070e7678fbc965ac0e0b4858cec10484068bfffa0bf965ac0457af601ed104840399787f1bf965ac053d8fb43e9104840c80c54c6bf965ac0419b1c3ee91048408046e9d2bf965ac0eee478aae81048406f0ca606bf965ac06b346f8be810484015f252fbbe965ac006b17d12e91048409f7cd525be965ac0ee409df2e810484016f5ee34be965ac0c5db943ce8104840e700c11cbd965ac048307a13e8104840cfa7e90ebd965ac03cdee4b7e8104840164042debc965ac095e12eb1e81048405eefa3bfbc965ac0112bed1eea1048408e2e2581bc965ac0acefb215ea1048406481655bbc965ac0b74f7dd6eb10484052a0aa9dbc965ac0b14a8ee0eb10484070e7678fbc965ac0e0b4858cec104840
  bbox:
  - -106.3554653
  - 48.1320824
  - -106.3552464
  - 48.1322329
  index_anchor_offset_m: 16.42
---

# 82003180 — Sargent, Charles C., House

615 Front St., Nashua, Valley County, Montana.

Status **finished**. GERS `47a586be-b34e-4f6a-ae5e-6382b05cd627`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003180.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 206m2 stepped vs 31x42ft (121m2) excl porches; shape incl porches/bay plausible, not clearly wrong

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003180 Sargent, Charles C., House — manual review**

- GERS: `47a586be-b34e-4f6a-ae5e-6382b05cd627`  City: Nashua  Address: 615 Front St.
- Script: `pipeline/manual/82003180.py`  Model: `models/montana/by-gers/47a586be-b34e-4f6a-ae5e-6382b05cd627/model.gltf` (108470 bytes, 710 tris, eave 4.55m total 8.15m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/82003180-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/82003180-Photos.pdf`; Photos PDF pp.1,3,5 (NW, S, W elevations); caption sheets interleaved). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: 1.5st Arts&Crafts shingle bungalow 31x42ft excl porches, gable projecting eaves, shed dormers N4/S3 casements, integral enclosed front porch band windows center door, east shed bay 6 narrow sash, paired 4/1 gable ends, 2 rear porches, 2 brick chimneys
- Photos NW/S/W viewed: light shingle, dark steep gable, full-width enclosed porch, shed dormer, east bay

### Iteration (render vs photo)
Render1 (az35, SE rear) hid enclosed front porch; render2 az215 NW photo viewpoint: porch band windows, shed dormer, east bay, chimneys read vs NW photo.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 206m2 stepped vs 31x42ft (121m2) excl porches; shape incl porches/bay plausible, not clearly wrong

### Gaps / inference (labeled)
- Exposed rafter ends / 4-over-1 lights simplified to panels
- Footprint ML-inflated vs documented main-block dims; composed within envelope
- Height: 1.5 stories + steep gable from text/photos; Overture height 4.34m approx eave; ridge/chimney estimated from photo proportions

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **fixed** — publishable; cache text read (`conflation/batch2/cache/82003180-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 206m2 vs documented 121m2 excl porches (~150 incl porches/bay): inflated but shape/address fit, not clearly wrong
- Largest discrepancies fixed: Porch band windows narrowed with posts/mullions (was merged dark band); Dormer casements separated; west windows narrowed; Eave bracket/rafter ends added; chimneys slimmed/muted.
- Render3: render3 (az215, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: Footprint 206m2 still ML-inflated vs 31x42ft+porches; identity/address/road match defensible, not held.
- Output: model.gltf 121144 bytes, 798 tris, eave 4.55m total 8.15m; metadata iterations=3, independentReview+gaps recorded.
