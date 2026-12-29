---
nrhp_ref: '80003347'
nrhp_refs_all:
- '80003347'
name: Windischar's General Blacksmith Shop
state: oregon
county: Marion
county_slug: marion
city: Mount Angel
address: 110 Sheridan St.
gers_id: 7082dc4b-b99a-423f-a016-7ba896d0026b
status: held
publishable: false
held_reason: Footprint 195m2 bbox16x24m vs Sec7 shop+barn 16ft wide x65ft total (~97m2); width contradicted,
  merges adjacent volume, needs rematch
lon: -122.7967615
lat: 45.0677539
eave_height_m: 4.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003347
  review: pipeline/manual-review/80003347-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 195m2 bbox16x24m vs Sec7 shop+barn 16ft wide x65ft total (~97m2); width contradicted,
    merges adjacent volume, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/80003347.py
model_file: models/oregon/marion/models-by-gers/7082dc4b-b99a-423f-a016-7ba896d0026b.gltf
index: models/oregon/marion/index.yaml
---

# 80003347 — Windischar's General Blacksmith Shop

110 Sheridan St., Mount Angel, Marion County, Oregon.

Status **held** — held: Footprint 195m2 bbox16x24m vs Sec7 shop+barn 16ft wide x65ft total (~97m2); width contradicted, merges adjacent volume, needs rematch. GERS `7082dc4b-b99a-423f-a016-7ba896d0026b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer)
