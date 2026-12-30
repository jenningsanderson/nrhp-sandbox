---
nrhp_ref: '86000363'
nrhp_refs_all:
- '86000363'
name: Scalplock Mountain Fire Lookout
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Accessible by trail connecting to Boundary Trail near Walton Ranger Station
gers_id: ef39890e-42de-4f5b-8978-e93c625e4e2f
status: finished
publishable: true
held_reason: null
lon: -113.57451662000001
lat: 48.30022404
eave_height_m: 5.0
total_height_m: 6.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000363
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000363.py
model_file: models/montana/flathead/models-by-gers/ef39890e-42de-4f5b-8978-e93c625e4e2f.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.57451662000001
  lat: 48.30022404
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000002abd80a8c5645cc05652dd126f2648400c48b192c5645cc08786c5a86b2648409c95a3b6c3645cc0a5fb94be6b264840ba0a73ccc3645cc0df07d6276f2648402abd80a8c5645cc05652dd126f264840
  bbox:
  - -113.5745641
  - 48.3001605
  - -113.5744454
  - 48.3002672
  index_anchor_offset_m: 1.42
---

# 86000363 — Scalplock Mountain Fire Lookout

Accessible by trail connecting to Boundary Trail near Walton Ranger Station, West Glacier, Flathead County, Montana.

Status **finished**. GERS `ef39890e-42de-4f5b-8978-e93c625e4e2f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000363.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- FLAGGED footprint mismatch: OSM/Overture polygon 8.8x11.8m (provisional, low confidence) vs text 14x14ft=4.27m cab; sculpted at true text scale centred on centroid, catwalk ~5.9m + east stair; polygon not stretched to.
- Modern solar panels + antenna mast on roof in photo p.1 excluded as later additions.
- Stair compass side (east, descending south) and basement-door face (south) inferred from single exterior photo; interior pp.3/5 not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
