---
nrhp_ref: '82001503'
nrhp_refs_all:
- '82001503'
name: Chappell-Swedenburg House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 990 Siskiyou Blvd.
gers_id: 539009f0-7dc0-4dde-b69f-a7cbff824273
status: held
publishable: false
held_reason: Footprint 410m2 oversize vs 43x55ft house (220m2); merges additions/extra mass, modelled
  on footprint, needs rematch
lon: -122.6988217
lat: 42.1882084
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001503
  review: pipeline/manual-review/82001503-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 410m2 oversize vs 43x55ft house (220m2); merges additions/extra mass, modelled
    on footprint, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 410m2 oversize vs 43x55ft house (220m2);
    merges additions/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after
    independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/82001503.py
model_file: models/oregon/jackson/models-by-gers/539009f0-7dc0-4dde-b69f-a7cbff824273.gltf
index: models/oregon/jackson/index.yaml
---

# 82001503 — Chappell-Swedenburg House

990 Siskiyou Blvd., Ashland, Jackson County, Oregon.

Status **held** — held: Footprint 410m2 oversize vs 43x55ft house (220m2); merges additions/extra mass, modelled on footprint, needs rematch. GERS `539009f0-7dc0-4dde-b69f-a7cbff824273`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001503.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 410m2 oversize vs 43x55ft house (220m2); merges additions/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after independent review.
