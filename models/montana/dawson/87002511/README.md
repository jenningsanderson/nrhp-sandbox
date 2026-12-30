---
nrhp_ref: '87002511'
nrhp_refs_all:
- '87002511'
name: Glendive Heat, Light and Power Company Power Plant
state: montana
county: Dawson
county_slug: dawson
city: Glendive
address: Clough St.
gers_id: f4115b12-cf63-48b1-a159-77ef7e9054a2
status: finished
publishable: true
held_reason: null
lon: -104.717883
lat: 47.1048034
eave_height_m: 7.4
total_height_m: 66.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002511.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002511.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002511
  review: pipeline/manual-review/87002511-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: Independent review recorded in judge_summary but no verdict or rubric scores; sculpting
    package verdict UNJUDGED (no JUDGE.md). Status field is separate.
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Plan fits 4x7-bay plant; stack (217ft) base modelled just behind NE footprint edge
    per text (rear of building), not inside plant.
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87002511.py
model_file: models/montana/dawson/models-by-gers/f4115b12-cf63-48b1-a159-77ef7e9054a2.gltf
index: models/montana/dawson/index.yaml
anchor:
  lon: -104.717883
  lat: 47.1048034
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000f7eae3a1ef2d5ac0596abddf688d4740af2479aeef2d5ac0cf328b506c8d474041b8020af52d5ac08d43fd2e6c8d4740897e6dfdf42d5ac0187b2fbe688d4740f7eae3a1ef2d5ac0596abddf688d4740
  bbox:
  - -104.718081
  - 47.104759
  - -104.717751
  - 47.104868
  index_anchor_offset_m: 17.54
---

# 87002511 — Glendive Heat, Light and Power Company Power Plant

Clough St., Glendive, Dawson County, Montana.

Status **finished**. GERS `f4115b12-cf63-48b1-a159-77ef7e9054a2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002511.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Plan fits 4x7-bay plant; stack (217ft) base modelled just behind NE footprint edge per text (rear of building), not inside plant.

## Gaps

- Gas regulator house, sheds, transformers/switchyard excluded: plant only
- Decorative/corbelled brickwork and relief panels simplified to pilaster strips + cornice bands; MDU roof sign not modelled
- Stack base placed just behind NE footprint edge (rear of building per text); exact base position relative to footprint is approximate
- Interior turbine/boiler hall volume not differentiated

## Judge / review summary

independentReview: recorded (separate agent)
