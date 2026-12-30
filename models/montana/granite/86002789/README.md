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
lon: -113.29652394
lat: 46.328799576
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
anchor:
  lon: -113.29652394
  lat: 46.328799576
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000190000009518bac8f3525cc0ef535568202a4740fb31f7dafd525cc00191346e202a474090f1cddbfd525cc002b1112d1e2a474062ad90a806535cc07f2e1a321e2a47408b2c3eaa06535cc03bc20e08192a474028147d9903535cc011436106192a474028147d9903535cc0ca68893a182a474077bd344500535cc00b2a0538182a4740d6dc764600535cc0fb26a83c152a47403c35f2d4fe525cc06667d13b152a4740d1f4c8d5fe525cc0a934bd1f122a4740afe53a32fb525cc0ebf5381d122a47400e057d33fb525cc09f22e2410e2a4740c67df502fd525cc034e2b8420e2a47404f1ce505fd525cc0bca2a53c042a4740d2393fc5f1525cc081e61835042a47407e3be4c1f1525cc028d8da560e2a474059840772f5525cc0e7165f590e2a47402f055a70f5525cc0a9007388132a47401385f12ef2525cc0eac1ee85132a4740b465af2df2525cc036392119172a4740c0ce4d9bf1525cc036392119172a47406dd0f297f1525cc07e50bc6f212a4740cbb84ec8f3525cc0a7cf6971212a47409518bac8f3525cc0ef535568202a4740
  bbox:
  - -113.2972818
  - 46.3282534
  - -113.2959957
  - 46.3291456
  index_anchor_offset_m: 11.07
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
