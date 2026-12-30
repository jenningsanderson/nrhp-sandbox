---
nrhp_ref: '79003721'
nrhp_refs_all:
- '79003721'
name: Ancient Order of Hibernians Hall
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 321--323 E. Commercial
gers_id: e8e177cd-4d16-4fcf-a3eb-be87b8170d8d
status: finished
publishable: true
held_reason: null
lon: -112.94927322000001
lat: 46.12930812
eave_height_m: 6.5
total_height_m: 10.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003721.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003721.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003721
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79003721.py
model_file: models/montana/deer_lodge/models-by-gers/e8e177cd-4d16-4fcf-a3eb-be87b8170d8d.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.94927322000001
  lat: 46.12930812
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000048761d1be3c5cc0e911fea089104740e6b809adbd3c5cc0092c25709010474090d0e000c43c5cc0a9a7ea799210474077fea325c53c5cc01e4d9aab8b104740048761d1be3c5cc0e911fea089104740
  bbox:
  - -112.9495329
  - 46.1292001
  - -112.9490769
  - 46.1294701
  index_anchor_offset_m: 3.86
---

# 79003721 — Ancient Order of Hibernians Hall

321--323 E. Commercial, Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `e8e177cd-4d16-4fcf-a3eb-be87b8170d8d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003721.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- MAJOR FOOTPRINT MISMATCH: polygon 30.6m wide = double NRHP 50ft/15.2m Commercial front; Cedar 23.6m matches 80ft. Hall in east half, west half empty; rematch required.
- Parapet 9.3m/peaks 10.55m photo proportion; no Overture height.
- Norman towers as projecting piers/flat caps (cones removed); photo shows oriel piers only. Fire escape omitted; south/west inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
