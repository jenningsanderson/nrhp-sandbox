---
nrhp_ref: '96000619'
nrhp_refs_all:
- '96000619'
name: Baldwin Market
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 765--781 Monroe St.
gers_id: 771cc63b-6c24-4716-84fc-a43e52c74f8d
status: held
publishable: false
held_reason: Footprint 20.0x9.1m rectangle contradicts nomination footprint 44x45ft (13.4x13.7m, two longitudinal
  false-front volumes); shape merges/truncates volumes, needs rematch/split
lon: -123.1046731
lat: 44.0514874
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000619.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000619.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000619
  review: pipeline/manual-review/96000619-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 20.0x9.1m rectangle contradicts nomination footprint 44x45ft (13.4x13.7m, two
    longitudinal false-front volumes); shape merges/truncates volumes, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED
    publishable->held by reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/96000619.py
model_file: models/oregon/lane/models-by-gers/771cc63b-6c24-4716-84fc-a43e52c74f8d.gltf
index: models/oregon/lane/index.yaml
---

# 96000619 — Baldwin Market

765--781 Monroe St., Eugene, Lane County, Oregon.

Status **held** — held: Footprint 20.0x9.1m rectangle contradicts nomination footprint 44x45ft (13.4x13.7m, two longitudinal false-front volumes); shape merges/truncates volumes, needs rematch/split. GERS `771cc63b-6c24-4716-84fc-a43e52c74f8d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000619.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED publishable->held by reviewer)
