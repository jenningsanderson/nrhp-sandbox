---
nrhp_ref: '82003168'
nrhp_refs_all:
- '82003168'
name: Little Bear School
state: montana
county: Gallatin
county_slug: gallatin
city: Gallatin Gateway
address: Bear Creek Rd.
gers_id: aa38e71b-6e3d-48a6-99b8-30d86a03e3bd
status: finished
publishable: true
held_reason: null
lon: -111.16687614
lat: 45.54659604
eave_height_m: 3.05
total_height_m: 5.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003168
  review: pipeline/manual-review/82003168-REVIEW.md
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
source_script: pipeline/manual/82003168.py
model_file: models/montana/gallatin/models-by-gers/aa38e71b-6e3d-48a6-99b8-30d86a03e3bd.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.16687614
  lat: 45.54659604
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 01030000000100000005000000efe0cc54adca5bc0286ac427f8c546404135142dafca5bc01c60e63bf8c54640d60bf43fafca5bc0294822eaf4c5464084b7ac67adca5bc0355200d6f4c54640efe0cc54adca5bc0286ac427f8c54640
  bbox:
  - -111.1669464
  - 45.5465343
  - -111.1668293
  - 45.546638
  index_anchor_offset_m: 83.58
---

# 82003168 — Little Bear School

Bear Creek Rd., Gallatin Gateway, Gallatin County, Montana.

Status **finished**. GERS `aa38e71b-6e3d-48a6-99b8-30d86a03e3bd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003168.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive reassignment W of addressed house; verify in field/OSM
- Privy S not modeled (no footprint)
- Colours from B/W photo + log text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/82003168-REVIEW.md`._
