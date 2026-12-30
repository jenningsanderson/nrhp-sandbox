---
nrhp_ref: '100005148'
nrhp_refs_all:
- '100005148'
name: Heritage Museum, The
state: montana
county: Lincoln
county_slug: lincoln
city: Libby
address: 34067 US 2
gers_id: a6834987-98e1-4b86-a312-c828b4a483ce
status: finished
publishable: true
held_reason: null
lon: -115.5432584153846
lat: 48.37217374615385
eave_height_m: 5.43
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005148
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100005148.py
model_file: models/montana/lincoln/models-by-gers/a6834987-98e1-4b86-a312-c828b4a483ce.gltf
index: models/montana/lincoln/index.yaml
anchor:
  lon: -115.5432584153846
  lat: 48.37217374615385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000d0000004e548039c4e25cc07a1b9b1da92f4840b29defa7c6e25cc00f513bb2a82f4840bd42d59ec8e25cc0f2576da3a62f4840b11e5267c9e25cc0a0c1a6cea32f484016e75e16c9e25cc03d64ca87a02f48402f2f6585c7e25cc074b10eec9d2f4840428c214ac5e25cc0b0cff7ae9c2f48409caf4802c3e25cc0df0bdd369d2f48406286c613c1e25cc0379325299f2f48407a9d1e25c0e25cc02a21b30ea22f48402c17e071c0e25cc058c7f143a52f484061b13cfec1e25cc0a4fca4daa72f48404e548039c4e25cc07a1b9b1da92f4840
  bbox:
  - -115.5435427
  - 48.3719691
  - -115.5429776
  - 48.3723485
  index_anchor_offset_m: 1.55
---

# 100005148 — Heritage Museum, The

34067 US 2, Libby, Lincoln County, Montana.

Status **finished**. GERS `a6834987-98e1-4b86-a312-c828b4a483ce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005148.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- twelve-sided building features a 130-foot-diameter first floor and a 30-foot-diameter cupola
- hand-peeled and notched the logs
- View looking east at the Heritage Museum facade (nomination photo caption)
- unique 12-sided log building and a 3-story matching cupola

## Gaps

- NPS Text and Photos PDFs not digitized (1965-byte PNG placeholder); sculpted from Historic Montana sign text + nomination/front photos, labeled
- Heights by photo proportion/person scale; Overture ML 5.43m rejected as roof-surface average for a 3-story cupola building
- Exact entrance face within west vertex inferred from 'looking east at facade' caption; sparse window placement inferred (walls mostly blank in photos)
- Other site buildings (cookhouse, pavilion, Swamp Creek hall) not modeled - matched building only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
