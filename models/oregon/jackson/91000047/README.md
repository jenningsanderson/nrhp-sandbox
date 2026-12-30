---
nrhp_ref: '91000047'
nrhp_refs_all:
- '91000047'
name: Ashland Depot Hotel, South Wing
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 624 A St.
gers_id: 061fe9b0-1dc7-4349-8cc9-27b5821af937
status: finished
publishable: true
held_reason: null
lon: -122.70563153999998
lat: 42.197776
eave_height_m: 4.5
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000047
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 29.3x14m = roof outline incl 6ft eaves; wall rect 25.7x10.3m matches 85'5x33'7
    text dims
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000047.py
model_file: models/oregon/jackson/models-by-gers/061fe9b0-1dc7-4349-8cc9-27b5821af937.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.70563153999998
  lat: 42.197776
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000b42d14fa2aad5ec0d531f845531945407369fcc22bad5ec0c6ec1b4e4f194540db745f2926ad5ec0029b73f04c194540a5ee6f7525ad5ec01eea2dd450194540b42d14fa2aad5ec0d531f84553194540
  bbox:
  - -122.705796
  - 42.1976605
  - -122.7054113
  - 42.1978538
  index_anchor_offset_m: 3.21
---

# 91000047 — Ashland Depot Hotel, South Wing

624 A St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `061fe9b0-1dc7-4349-8cc9-27b5821af937`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000047.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 29.3x14m = roof outline incl 6ft eaves; wall rect 25.7x10.3m matches 85'5x33'7 text dims

## Gaps

- Render1 fix: hip ridge raised 7.0->7.8m for photo roof pitch; stickwork rectangles below sills and transom lights simplified to trim/brackets
- Footprint includes eaves; walls inset to nomination dimensions inside footprint envelope

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000047 Ashland Depot Hotel, South Wing (Ashland) — manual review**

GERS: 061fe9b0-1dc7-4349-8cc9-27b5821af937

### Evidence (nomination text read + photos viewed)
- Text: 1-story 33'7x85'5 wood frame, hipped shingle roof 6ft overhangs, shiplap, stickwork, brackets, paired tall sash bays 6 east/7 west, transoms, grey lower/reddish trim
- Photos viewed: long low depot volume, broad hip roof, tall paired windows, trackside elevation

### Gaps / simplifications
- Render1 fix: hip ridge raised 7.0->7.8m for photo roof pitch; stickwork rectangles below sills and transom lights simplified to trim/brackets
- Footprint includes eaves; walls inset to nomination dimensions inside footprint envelope

### Footprint
Footprint 29.3x14m = roof outline incl 6ft eaves; wall rect 25.7x10.3m matches 85'5x33'7 text dims

### Iteration
Render1 viewed against photos, largest discrepancies fixed, render2 viewed. Renders: render1, render2. Eave 4.5 m, total 6.9 m, 606 triangles, 92668 bytes. Held: False.

### Independent review (render3, reviewer did not sculpt) — FIXED publishable
Cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed. Hip ridge 7.8->6.9m (photo pitch), single windows -> paired sash density (14 west/12 east panels = 7/6 bays), eave brackets lowered/inset (were tabs through roof slope). Footprint 403m2 is roof outline incl 6ft eaves; walls inset to 85'5x33'7 text dims — challenged, stands. Iterations: 3. Output: 92668 bytes, 606 tris, eave 4.5m total 6.9m. Held: False.
