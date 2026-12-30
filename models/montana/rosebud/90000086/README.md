---
nrhp_ref: '90000086'
nrhp_refs_all:
- '90000086'
name: Brotherhood of Locomotive Engineers Hall
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: 262 S. 7th Ave.
gers_id: 909c8459-6bd5-4fc0-946d-219fcaf029b4
status: finished
publishable: true
held_reason: null
lon: -106.67981662
lat: 46.26204836
eave_height_m: 3.1
total_height_m: 6.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000086
  review: pipeline/manual-review/90000086-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000086.py
model_file: models/montana/rosebud/models-by-gers/909c8459-6bd5-4fc0-946d-219fcaf029b4.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.67981662
  lat: 46.26204836
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 0103000000010000000500000065c2d43b81ab5ac012013dc38a214740cfd14fdd81ab5ac0fa8a24308c214740e008f76f83ab5ac0efb490db8a2147404059e7ce82ab5ac0072ba96e8921474065c2d43b81ab5ac012013dc38a214740
  bbox:
  - -106.6798973
  - 46.2620066
  - -106.6797628
  - 46.2620907
  index_anchor_offset_m: 1.03
---

# 90000086 — Brotherhood of Locomotive Engineers Hall

262 S. 7th Ave., Forsyth, Rosebud County, Montana.

Status **finished**. GERS `909c8459-6bd5-4fc0-946d-219fcaf029b4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000086.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive footprint (see evidence); if field/OSM shows hall merged into 5295fa09, rematch needed
- Colours white stucco per text, B/W photo

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/90000086-REVIEW.md`._
