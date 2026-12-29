---
nrhp_ref: '85000144'
nrhp_refs_all:
- '85000144'
name: Silcox Hut
state: oregon
county: Clackamas
county_slug: clackamas
city: Timberline Lodge
address: Timberline Rd.
gers_id: cf5fc36d-e893-49f9-b84d-fdc839f7ce82
status: held
publishable: false
held_reason: Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled
  on footprint, needs rematch
lon: -121.7094854
lat: 45.3446261
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000144
  review: pipeline/manual-review/85000144-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled
    on footprint, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 339m2 oversize vs 60x27ft hut (150m2 max);
    merges terrace/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after
    independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/85000144.py
model_file: models/oregon/clackamas/models-by-gers/cf5fc36d-e893-49f9-b84d-fdc839f7ce82.gltf
index: models/oregon/clackamas/index.yaml
---

# 85000144 — Silcox Hut

Timberline Rd., Timberline Lodge, Clackamas County, Oregon.

Status **held** — held: Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled on footprint, needs rematch. GERS `cf5fc36d-e893-49f9-b84d-fdc839f7ce82`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000144.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after independent review.
