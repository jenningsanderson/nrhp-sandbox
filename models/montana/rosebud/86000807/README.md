---
nrhp_ref: '86000807'
nrhp_refs_all:
- '86000807'
name: Rosebud County Courthouse
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: 1250 Main St.
gers_id: 09201d6c-a003-40da-aa30-2fda4cefe8ba
status: finished
publishable: true
held_reason: null
lon: -106.675213
lat: 46.2677702
eave_height_m: 5.0
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000807.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000807.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000807
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: footprint is a 28.6x20.6m rotated rectangle fitting the main block, but
    its north edge is indented in the polygon (ML artifact and/or NE shed); modeled straight per text
    symmetry. South portico/steps/globe lamps project beyond polygon as in reality.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000807.py
model_file: models/montana/rosebud/models-by-gers/09201d6c-a003-40da-aa30-2fda4cefe8ba.gltf
index: models/montana/rosebud/index.yaml
---

# 86000807 — Rosebud County Courthouse

1250 Main St., Forsyth, Rosebud County, Montana.

Status **finished**. GERS `09201d6c-a003-40da-aa30-2fda4cefe8ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000807.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Neo-Classical style two story, reinforced concrete and masonry building constructed on an elevated sandstone foundation
- colossal pedimented frontispiece dominating the south-facing central entrance
- Seven wide steps flanked by two globe lamps raised on concrete pedestals
- small masonry balustraded balcony supported by two decorative brackets
- pair of columns extend from a pedestal atop the foundation to the entablature under the pediment and are capped by Ionic capitals
- giant order pediment that features a single light oval window in the tympanum

## Footprint mismatch

Minor: footprint is a 28.6x20.6m rotated rectangle fitting the main block, but its north edge is indented in the polygon (ML artifact and/or NE shed); modeled straight per text symmetry. South portico/steps/globe lamps project beyond polygon as in reality.

## Gaps

- Heights by photo proportion vs 28.6m south facade; manifest area-default 8.85m rejected. Total 18.6m is dome top; 20ft flagpole modeled above and excluded from total.
- Clock faces are blank discs (no hands/numerals); egg-and-dart/rosette molding and Ionic volutes simplified.
- North elevation fenestration partly inferred from text; sandstone NE shed approximated as small block inside footprint.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
