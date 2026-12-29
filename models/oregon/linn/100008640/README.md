---
nrhp_ref: '100008640'
nrhp_refs_all:
- '100008640'
name: Riverside Community Hall
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 35293 Riverside Dr. SW
gers_id: 51cb8686-11bc-43ec-a974-83f552ce24f2
status: finished
publishable: true
held_reason: null
lon: -123.1602204
lat: 44.5999095
eave_height_m: 5.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008640
  review: pipeline/manual-review/100008640-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100008640.py
model_file: models/oregon/linn/models-by-gers/51cb8686-11bc-43ec-a974-83f552ce24f2.gltf
index: models/oregon/linn/index.yaml
---

# 100008640 — Riverside Community Hall

35293 Riverside Dr. SW, Albany, Linn County, Oregon.

Status **finished**. GERS `51cb8686-11bc-43ec-a974-83f552ce24f2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100008640.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination PDFs not digitized (PNG placeholders); substitute sources labelled, unseen elevations inferred from footprint/photo
- Colours from substitute colour photo

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
