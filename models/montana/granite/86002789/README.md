---
nrhp_ref: '86002789'
nrhp_refs_all:
- '86002789'
name: Philipsburg Grade School
state: montana
county: Granite
county_slug: granite
city: Philipsburg
address: W of Schnepel St.
gers_id: 0ecef72d-9a61-425a-abd4-2dd10ca564ea
status: finished
publishable: true
held_reason: null
lon: -113.2965172
lat: 46.3286995
eave_height_m: 5.43
total_height_m: 21.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002789.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002789.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002789
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is the whole merged school complex (~99x99m incl. later
    additions), not the 1896 building. Modeled 1896 block + 1927 rear block in north part of polygon;
    remainder left empty. Overture ML height 5.43m rejected.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002789.py
model_file: models/montana/granite/models-by-gers/0ecef72d-9a61-425a-abd4-2dd10ca564ea.gltf
index: models/montana/granite/index.yaml
---

# 86002789 — Philipsburg Grade School

W of Schnepel St., Philipsburg, Granite County, Montana.

Status **finished**. GERS `0ecef72d-9a61-425a-abd4-2dd10ca564ea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002789.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- A 3 1/2 story five bay brick and granite school with a four story tower in the center
- intersecting gable roof with a hip roof on the back addition and the tower
- closed gable ends form a triangular pediment with modillions
- Circular windows are located in each of these pediments
- large, arched granite entrance is located in the center at the base of the tower
- Granite is also used for the lintels, floor coursing and foundation

## Footprint mismatch

MAJOR: Overture footprint is the whole merged school complex (~99x99m incl. later additions), not the 1896 building. Modeled 1896 block + 1927 rear block in north part of polygon; remainder left empty. Overture ML height 5.43m rejected.

## Gaps

- Footprint is whole merged school complex (~99x99m); 1896 block placement in north of polygon and south-facing front are interpretation, exact siting unverified
- Block dimensions (34x13m) and heights estimated from story count/photo proportion; no dimensions in nomination
- 1927 rear addition simplified to hip-roof block; later side addition/fire-escape slide in photo not modeled
- Belfry openings are dark inset arches, not true voids

## Judge / review summary

_No judge/review summary recorded in index.yaml._
