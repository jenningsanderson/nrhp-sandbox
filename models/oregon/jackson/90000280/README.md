---
nrhp_ref: '90000280'
nrhp_refs_all:
- '90000280'
name: Tayler--Phipps Building
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 221--225 E. Main St.
gers_id: 39085149-e838-4fff-9ef9-c8add91a3b1e
status: finished
publishable: true
held_reason: null
lon: -122.87192542222222
lat: 42.327044055555554
eave_height_m: 8.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000280
  review: pipeline/manual-review/90000280-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED
    publishable->held by reviewer) independentReviewNote: same-agent critical judge second/third pass
    (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/90000280.py
model_file: models/oregon/jackson/models-by-gers/39085149-e838-4fff-9ef9-c8add91a3b1e.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87192542222222
  lat: 42.327044055555554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000009000000bb78e4b4ccb75ec03930140bd729454051fc732ccab75ec00e1bc0b6d92945404aa6f919cdb75ec0a5f5b704e0294540a3bdb0ebcdb75ec0e19dd733df294540b43fab27ceb75ec0c91352c8df294540f559af33cfb75ec0411cdab6de2945400d5762f9ceb75ec065de4f32de294540f5faeeb1cfb75ec024377980dd294540bb78e4b4ccb75ec03930140bd7294540
  bbox:
  - -122.8720517
  - 42.3268751
  - -122.8717147
  - 42.327149
  index_anchor_offset_m: 4.48
---

# 90000280 — Tayler--Phipps Building

221--225 E. Main St., Medford, Jackson County, Oregon.

Status **finished**. GERS `39085149-e838-4fff-9ef9-c8add91a3b1e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000280.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Depth +2.6m vs text
- Signage not lettered

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED publishable->held by reviewer) independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review
