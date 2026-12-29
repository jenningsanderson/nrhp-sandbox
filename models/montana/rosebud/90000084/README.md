---
nrhp_ref: '90000084'
nrhp_refs_all:
- '90000084'
name: Anderson, Herman and Hannah, House
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: 209 S. 7th Ave.
gers_id: eda07fc5-7d3b-4af4-b163-3669acf0da41
status: finished
publishable: true
held_reason: null
lon: -106.6795465
lat: 46.2625854
eave_height_m: 5.57
total_height_m: 9.72
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000084
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000084.py
model_file: models/montana/rosebud/models-by-gers/eda07fc5-7d3b-4af4-b163-3669acf0da41.gltf
index: models/montana/rosebud/index.yaml
---

# 90000084 — Anderson, Herman and Hannah, House

209 S. 7th Ave., Forsyth, Rosebud County, Montana.

Status **finished**. GERS `eda07fc5-7d3b-4af4-b163-3669acf0da41`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000084.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story building, wood-framed with a cross-gable roof
- 1 1/2 story gabled addition
- exterior walls are surfaced with clapboard siding, and the gable ends are surfaced with diamondpatterned wood shingles
- large shed-roofed porch running along much of the home's north and west elevations
- single-story octagonal bay exists just east of the porch on the north elevation
- prominent two-story cutaway bay is on the south elevation

## Gaps

- FOOTPRINT MISMATCH (provisional, low confidence): polygon 17.7x8.7m + 7.3x5.2m south protrusion excludes porch/bays and protrusion exceeds cutaway bay (may merge garage/yard); porch sculpted proud north/west, bay inside protrusion.
- Green trim only via accent material (shared trim cream); diamond shingle pattern not textured; south/east fenestration inferred from text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
