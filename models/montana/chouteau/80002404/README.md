---
nrhp_ref: '80002404'
nrhp_refs_all:
- '80002404'
name: Chouteau County Courthouse
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: 1308 Franklin St.
gers_id: 0e8a2d76-b328-45ff-8aa0-5c389cf099c1
status: finished
publishable: true
held_reason: null
lon: -110.671618
lat: 47.817644
eave_height_m: 9.4
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002404
  review: pipeline/manual-review/80002404-REVIEW.md
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002404.py
model_file: models/montana/chouteau/models-by-gers/0e8a2d76-b328-45ff-8aa0-5c389cf099c1.gltf
index: models/montana/chouteau/index.yaml
---

# 80002404 — Chouteau County Courthouse

1308 Franklin St., Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `0e8a2d76-b328-45ff-8aa0-5c389cf099c1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002404.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Polygon merges 62x88ft main + rear addition; roof slab longer than main block
- Tower dome pyramidal approximation, 1884 pediment not lettered
- Colours from B/W photos + brick text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/80002404-REVIEW.md`._
