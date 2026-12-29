---
nrhp_ref: '100012464'
nrhp_refs_all:
- '100012464'
name: Billings First Congregational Church
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 310 North 27th Street
gers_id: cbc2bfc3-2a03-4c74-8e2f-35521cc1c6bf
status: finished
publishable: true
held_reason: null
lon: -108.5069353
lat: 45.7845481
eave_height_m: 5.0
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012464
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR-ish: Overture footprint is an irregular diagonal heptagon (~33x31m bbox,
    ML outline, no height) whose edges do not correspond to the phased rectangular wings. Modeled sanctuary/tower/entrance/parish/education
    blocks inside the bbox oriented to east/N 27th frontage; wall lines are evidence-form, not polygon-following.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100012464.py
model_file: models/montana/yellowstone/models-by-gers/cbc2bfc3-2a03-4c74-8e2f-35521cc1c6bf.gltf
index: models/montana/yellowstone/index.yaml
---

# 100012464 — Billings First Congregational Church

310 North 27th Street, Billings, Yellowstone County, Montana.

Status **finished**. GERS `cbc2bfc3-2a03-4c74-8e2f-35521cc1c6bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100012464.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- church leaders commissioned a north-side Parish House wing in 1928, adding classrooms and assembly spaces. An education wing followed in 1951, and the current Modern style addition replaced the 1883 church and part of the 1928 addition in 1957 (Historic Montana)
- East elevation of the church, view to the southwest (Historic Montana photo caption, photo viewed)
- The church building as it stands today was built in 3 phases between 1928 and 1957
- tall, narrow tower featuring a cross at its top; main entrance centered with concrete steps to glass doors (photo, verified visually)

## Footprint mismatch

MAJOR-ish: Overture footprint is an irregular diagonal heptagon (~33x31m bbox, ML outline, no height) whose edges do not correspond to the phased rectangular wings. Modeled sanctuary/tower/entrance/parish/education blocks inside the bbox oriented to east/N 27th frontage; wall lines are evidence-form, not polygon-following.

## Gaps

- NO NOMINATION TEXT/PHOTOS: NPS pdfhost returns 'Unknown Asset' placeholder for this Dec 2025 listing (fetched sequentially, viewed). Model from Historic Montana text/photos + east-elevation photo only.
- FOOTPRINT irregular ML heptagon (see footprintMismatch); wing dimensions/placement inferred within bbox.
- All heights inferred from photo proportion; Overture height absent (manifest area-default 5.0m rejected).
- West/rear elevations unseen; education-wing fenestration inferred. Pride banners in photo are temporary and not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
