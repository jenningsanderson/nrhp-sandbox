---
nrhp_ref: '97000127'
nrhp_refs_all:
- '97000127'
name: Our Lady of Perpetual Help Roman Catholic Church
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 147 N. H St.
gers_id: 1f02fe26-eca2-4a5f-be51-0cc624ef0990
status: finished
publishable: true
held_reason: null
lon: -123.06503199999999
lat: 43.79910192727272
eave_height_m: 5.2
total_height_m: 12.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000127
  review: pipeline/manual-review/97000127-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint omits west wing/belfry; wing modelled beyond footprint from nomination
    evidence
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable with footprint mismatch flagged (not held). Script
    `pipeline/manual/97000127.py`, renders render1/render2/render3. independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000127.py
model_file: models/oregon/lane/models-by-gers/1f02fe26-eca2-4a5f-be51-0cc624ef0990.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.06503199999999
  lat: 43.79910192727272
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000a321e3512ac45ec035ef384547e64540264b523e29c45ec00b708b4347e64540b0ecdd7a28c45ec0cf23905c48e645409ef7b5e427c45ec03a64b95b48e645400938dfe327c45ec0ce1d58e949e645401b2d077a28c45ec063dd2eea49e64540326c393c29c45ec05110e1044be64540af42ca4f2ac45ec0e6cfb7054be64540f000aa132bc45ec0b6db89ed49e6454085c080142bc45ec08e62145f48e64540a321e3512ac45ec035ef384547e64540
  bbox:
  - -123.0651294
  - 43.7990498
  - -123.0649347
  - 43.7991645
  index_anchor_offset_m: 0.57
---

# 97000127 — Our Lady of Perpetual Help Roman Catholic Church

147 N. H St., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `1f02fe26-eca2-4a5f-be51-0cc624ef0990`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000127.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint omits west wing/belfry; wing modelled beyond footprint from nomination evidence

## Gaps

- FOOTPRINT MISMATCH: Overture footprint is octagon+east porch only - west wing/belfry absent; wing added west of footprint from text/photos (length/width estimated from photos+55ft overall plan), so model extends beyond footprint
- Text overall plan 30x55ft conflicts footprint octagon 12.7m across (faces 5.3m match photo face/height ratio); footprint scale retained, discrepancy flagged
- Overture heightM 4.26 (ML) is below eave, ignored; heights from ceiling/photos. Lantern cross + belfry spire removed, omitted

## Judge / review summary

Review verdicts: Verdict: publishable with footprint mismatch flagged (not held). Script `pipeline/manual/97000127.py`, renders render1/render2/render3. independentReview: recorded (separate agent)
