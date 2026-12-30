---
nrhp_ref: '87001814'
nrhp_refs_all:
- '87001814'
name: Hamill House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 205 S. Church
gers_id: 390a6b27-9059-4690-ab19-6978026b292a
status: finished
publishable: true
held_reason: null
lon: -111.03054115999998
lat: 45.67699076
eave_height_m: 6.9
total_height_m: 9.94
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001814.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001814.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001814
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001814.py
model_file: models/montana/gallatin/models-by-gers/390a6b27-9059-4690-ab19-6978026b292a.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03054115999998
  lat: 45.67699076
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000050000005aec9ba0f2c15bc0db8b683ba6d646404ecbb4a2f2c15bc0d9092fc1a9d64640933a5c06f7c15bc05c8c26bca9d646409f5b4304f7c15bc05e0e6036a6d646405aec9ba0f2c15bc0db8b683ba6d64640
  bbox:
  - -111.0307022
  - 45.6769474
  - -111.0304338
  - 45.6770555
  index_anchor_offset_m: 2.4
---

# 87001814 — Hamill House

205 S. Church, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `390a6b27-9059-4690-ab19-6978026b292a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001814.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Eave 4.5m/ridge 9.0m from photo ratio; Overture lidar height 6.9m lies between, manifest total 11.33m rejected as implausible for 1.5 stories.
- Main block set back inside rectangular Overture footprint so porch/bay project; NE/NW footprint corners are OSM simplification.
- Lattice gable approximated by diagonal strips; vines omitted. Chimney brick uses accent material (4-material writer).
- Side/rear fenestration inferred (only front photo in nomination).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
