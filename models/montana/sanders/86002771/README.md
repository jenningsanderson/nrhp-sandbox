---
nrhp_ref: '86002771'
nrhp_refs_all:
- '86002771'
name: Ainsworth House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 911 Maiden Ln.
gers_id: d0e921a2-1940-4140-9597-2d0c09ab400c
status: finished
publishable: true
held_reason: null
lon: -115.35623752499998
lat: 47.59511805900007
eave_height_m: 3.7
total_height_m: 7.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002771
  review: pipeline/manual-review/86002771-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 17.3x14.9m/162m2 rectangle likely includes porches; walls follow polygon,
    porches project beyond it. Overture h5.61 vs ridge 7.3 (1.5-story steep gable per photo).
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002771.py
model_file: models/montana/sanders/models-by-gers/d0e921a2-1940-4140-9597-2d0c09ab400c.gltf
index: models/montana/sanders/index.yaml
---

# 86002771 — Ainsworth House

911 Maiden Ln., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `d0e921a2-1940-4140-9597-2d0c09ab400c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002771.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 17.3x14.9m/162m2 rectangle likely includes porches; walls follow polygon, porches project beyond it. Overture h5.61 vs ridge 7.3 (1.5-story steep gable per photo).

## Gaps

- Carriage house + ca.1949 garage excluded
- Brackets/flaired base simplified; screened porch shown open
- Upper windows placed on wall plane below gable (roof geometry intersects)

## Judge / review summary

independentReview: recorded (separate agent)
