---
nrhp_ref: '93001145'
nrhp_refs_all:
- '93001145'
name: Rocky Valley Lutheran Church
state: montana
county: Sheridan
county_slug: sheridan
city: Dooley
address: Jct. of Ueland St. and unnamed Co. Rd.
gers_id: 7cac015b-0bba-433f-9015-497d60c61476
status: finished
publishable: true
held_reason: null
lon: -104.38878655999997
lat: 48.881579669000075
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001145
  review: pipeline/manual-review/93001145-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'Footprint 14.7x9.5m vs text 40x28ft (12.2x8.5m): ML polygon likely includes tower
    projection; followed as-is, tower placed at west edge.'
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001145.py
model_file: models/montana/sheridan/models-by-gers/7cac015b-0bba-433f-9015-497d60c61476.gltf
index: models/montana/sheridan/index.yaml
---

# 93001145 — Rocky Valley Lutheran Church

Jct. of Ueland St. and unnamed Co. Rd., Dooley, Sheridan County, Montana.

Status **finished**. GERS `7cac015b-0bba-433f-9015-497d60c61476`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001145.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 14.7x9.5m vs text 40x28ft (12.2x8.5m): ML polygon likely includes tower projection; followed as-is, tower placed at west edge.

## Gaps

- No Overture height; heights by photo proportion
- Round tower window squared at this polygon count
- East exterior chimney 'now gone' per text - omitted, scar strip not modelled
- Weathered unpainted colour from text; photos B&W

## Judge / review summary

independentReview: recorded (separate agent)
