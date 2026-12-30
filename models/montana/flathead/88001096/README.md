---
nrhp_ref: '88001096'
nrhp_refs_all:
- '88001096'
name: Walsh's, Johnnie, Guest Lodge
state: montana
county: Flathead
county_slug: flathead
city: Big Prairie
address: Glacier National Park
gers_id: f471e45e-b9a2-4d1a-9ce4-b7c4369b159f
status: finished
publishable: true
held_reason: null
lon: -114.31824758
lat: 48.80418356
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001096
  review: pipeline/manual-review/88001096-REVIEW.md
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001096.py
model_file: models/montana/flathead/models-by-gers/f471e45e-b9a2-4d1a-9ce4-b7c4369b159f.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31824758
  lat: 48.80418356
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t1/phase1.json
  footprint_wkb_hex: 01030000000100000005000000466348a95f945cc03df3cd91f06648406add06b55f945cc0c83e6df9ed6648401200d2ed5b945cc003cde7dced664840ef8513e25b945cc079814875f0664840466348a95f945cc03df3cd91f0664840
  bbox:
  - -114.3183415
  - 48.804134
  - -114.3181081
  - 48.8042166
  index_anchor_offset_m: 45.61
---

# 88001096 — Walsh's, Johnnie, Guest Lodge

Glacier National Park, Big Prairie, Flathead County, Montana.

Status **finished**. GERS `f471e45e-b9a2-4d1a-9ce4-b7c4369b159f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001096.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint length merges lodge+deck/screen room; dormer junctions simplified
- Log privy contributing not modeled
- Colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/88001096-REVIEW.md`._
