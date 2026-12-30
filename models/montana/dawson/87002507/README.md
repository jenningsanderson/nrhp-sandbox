---
nrhp_ref: '87002507'
nrhp_refs_all:
- '87002507'
name: Northern Pacific Railroad Settling Tanks
state: montana
county: Dawson
county_slug: dawson
city: Glendive
address: Towne and Clough Sts.
gers_id: a4fe4fc0-2678-47f9-9ab1-54b688682d27
status: finished
publishable: true
held_reason: null
lon: -104.71782195714286
lat: 47.10682702857143
eave_height_m: 5.3
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002507
  review: pipeline/manual-review/87002507-REVIEW.md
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
  footprint_mismatch: 'MAJOR: Overture polygon is a 15.0x26.7m irregular blob, not the circular/semicircular
    tanks; it extends ~4.5m north beyond the semicircular tank (yard/residence merged). Evidence form
    sculpted to centroid/south extent; do not trust polygon edges.'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87002507.py
model_file: models/montana/dawson/models-by-gers/a4fe4fc0-2678-47f9-9ab1-54b688682d27.gltf
index: models/montana/dawson/index.yaml
anchor:
  lon: -104.71782195714286
  lat: 47.10682702857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000006e4cf49eef2d5ac088b02b77b08d4740a8cefe9bf22d5ac00bd7fe29b08d47400176244df22d5ac0fc3b365daa8d47400dc51d6ff22d5ac0d9999da0a88d47406e4cf49eef2d5ac062218491a88d4740200e6d5bef2d5ac055f7c8e6aa8d47406e4cf49eef2d5ac088b02b77b08d4740
  bbox:
  - -104.7179327
  - 47.1067068
  - -104.7177342
  - 47.1069478
  index_anchor_offset_m: 11.69
---

# 87002507 — Northern Pacific Railroad Settling Tanks

Towne and Clough Sts., Glendive, Dawson County, Montana.

Status **finished**. GERS `a4fe4fc0-2678-47f9-9ab1-54b688682d27`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002507.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

MAJOR: Overture polygon is a 15.0x26.7m irregular blob, not the circular/semicircular tanks; it extends ~4.5m north beyond the semicircular tank (yard/residence merged). Evidence form sculpted to centroid/south extent; do not trust polygon edges.

## Gaps

- Caretaker/pumper residence NE (Photo p.5) excluded: matched complex only
- Tank diameters/positions estimated (no plan dimensions in text); wall height 10ft and semicircular north tank are from text
- Asphalt-sheet vs vertical-board siding distinction simplified; post-and-beam structure not shown

## Judge / review summary

independentReview: recorded (separate agent)
