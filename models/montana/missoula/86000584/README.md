---
nrhp_ref: '86000584'
nrhp_refs_all:
- '86000584'
name: Camp Paxson Boy Scout Camp (24MO77)
state: montana
county: Missoula
county_slug: missoula
city: Lolo National Forest
address: Seeley Lake
gers_id: 87224841-f1df-4258-b8c3-e6e78b87ca04
status: finished
publishable: true
held_reason: null
lon: -113.51817683333334
lat: 47.18825557333333
eave_height_m: 3.1
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000584
  review: pipeline/manual-review/86000584-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000584.py
model_file: models/montana/missoula/models-by-gers/87224841-f1df-4258-b8c3-e6e78b87ca04.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.51817683333334
  lat: 47.18825557333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1.json
  footprint_wkb_hex: 0103000000010000000f000000b1091f0027615cc040ad58b219984740dfb595a828615cc01b13bde71b984740569e40d829615cc0d52478431a9847404447bc862a615cc0e070d52b1b984740ea40d6532b615cc0c9be750f1a9847401907f2472c615cc05d1cf0541b98474060cac0012d615cc0e15c68531a9847401fe16a532b615cc0ca3a771618984740a8f287b02b615cc041fb4795179847407f6209102a615cc0f54fcb6a15984740506b3fbe29615cc072570adc1598474009a8700429615cc05bd3bce3149847404b6f247527615cc012bf620d17984740e5304e3228615cc01101e20918984740b1091f0027615cc040ad58b219984740
  bbox:
  - -113.518372
  - 47.1881375
  - -113.5180054
  - 47.1883516
  index_anchor_offset_m: 122.03
---

# 86000584 — Camp Paxson Boy Scout Camp (24MO77)

Seeley Lake, Lolo National Forest, Missoula County, Montana.

Status **finished**. GERS `87224841-f1df-4258-b8c3-e6e78b87ca04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000584.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Main lodge only; other 19 contributing log structures not modeled
- Irregular ML polygon under-traces nominal 76x60ft lodge; roof prism simplified
- Entry porch slab/posts removed by judge (floating); door panels remain

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/86000584-REVIEW.md`._
