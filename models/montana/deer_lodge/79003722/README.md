---
nrhp_ref: '79003722'
nrhp_refs_all:
- '79003722'
name: City Hall
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 401 E. Commercial
gers_id: 86d9e915-3d11-4d85-8c04-b0288d2f7544
status: finished
publishable: true
held_reason: null
lon: -112.94819282
lat: 46.12930342
eave_height_m: 6.2
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003722.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003722.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003722
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79003722.py
model_file: models/montana/deer_lodge/models-by-gers/86d9e915-3d11-4d85-8c04-b0288d2f7544.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.94819282
  lat: 46.12930342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000662bd43fad3c5cc0bca882f68f104740ff5657aab03c5cc0681ab913911047403adf991ab23c5cc09cd6129788104740a1b316b0ae3c5cc08524b37a87104740662bd43fad3c5cc0bca882f68f104740
  bbox:
  - -112.9483706
  - 46.1291345
  - -112.9480743
  - 46.1294274
  index_anchor_offset_m: 3.38
---

# 79003722 — City Hall

401 E. Commercial, Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `86d9e915-3d11-4d85-8c04-b0288d2f7544`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003722.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- long detached rectangular form, 53 x 102 feet
- entrance (facing Commercial Street) is marked by a centralized brick, dentiled arch resting on Corinthian pilasters
- A Moorish Keyhole arch window is placed above the doorway
- Northeast projecting bay is capped by a French chateau roof and a classical dormer
- Northwest projecting bay serves as a stair tower
- diagonally placed one-over-one double hung windows

## Gaps

- Footprint 16.5x29.4m vs text 53x102ft (16.2x31.1m): length 1.7m short, kept on OSM footprint; towers/bays project beyond rectangle per photos.
- Heights photo-ratio, ML 6.20m superseded; clock tower removed 1970s not modeled; east/south windows inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
