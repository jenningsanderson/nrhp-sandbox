---
nrhp_ref: '86000844'
nrhp_refs_all:
- '86000844'
name: Lick Creek Guard Station
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: Wallowa-Whitman National Forest
gers_id: ec8fb6f9-5ccf-424f-a5b3-4a7822162822
status: held
publishable: false
held_reason: district footprint unassigned to specific contributing building; verify which building GERS
  ec8fb6f9 represents before publishing
lon: -117.0322741
lat: 45.1627024
eave_height_m: 3.1
total_height_m: 5.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000844
  review: pipeline/manual-review/86000844-REVIEW.md
quality:
  verdict: held
  held_reason: district footprint unassigned to specific contributing building; verify which building
    GERS ec8fb6f9 represents before publishing
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 129m2 square vs rectangular cabin/barn forms in text/photos
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD pending building assignment (machine-readable held flag
    set); other 4 contributing buildings not in packet. | Verdict: HELD preserved pending building assignment.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86000844.py
model_file: models/oregon/wallowa/models-by-gers/ec8fb6f9-5ccf-424f-a5b3-4a7822162822.gltf
index: models/oregon/wallowa/index.yaml
---

# 86000844 — Lick Creek Guard Station

Wallowa-Whitman National Forest, Enterprise, Wallowa County, Oregon.

Status **held** — held: district footprint unassigned to specific contributing building; verify which building GERS ec8fb6f9 represents before publishing. GERS `ec8fb6f9-5ccf-424f-a5b3-4a7822162822`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000844.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

129m2 square vs rectangular cabin/barn forms in text/photos

## Gaps

- HELD: single square 11.3x11.2m footprint for 5-building district cannot be assigned to a specific contributing building from queue evidence; namesake Office modelled rooted in footprint at cabin proportions (10.4x7.4m inside footprint)
- Other 4 contributing buildings not in this GERS packet
- Heights from 1.5-story text + photo proportion; no Overture height

## Judge / review summary

Review verdicts: Verdict: HELD pending building assignment (machine-readable held flag set); other 4 contributing buildings not in packet. | Verdict: HELD preserved pending building assignment. independentReview: recorded (separate agent)
