---
nrhp_ref: '80002420'
nrhp_refs_all:
- '80002420'
name: Granite County Jail
state: montana
county: Granite
county_slug: granite
city: Philipsburg
address: Kearney St.
gers_id: 99cd4f11-ad61-42a2-b936-38fc0054de86
status: finished
publishable: true
held_reason: null
lon: -113.2934247
lat: 46.3334587
eave_height_m: 9.98
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002420
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: GERS building 99cd4f11-ad61-42a2-b936-38fc0054de86 is named ''Granite County
    Courthouse'' in Overture (manifest confidence low/provisional) - the courthouse across the street,
    not the jail; its 28x30m notched polygon and 9.98/17.67m heights are not the jail. Evidence-form model
    (~22x11m, tower 13.7m=45ft text) sculpted at footprint centroid aligned to footprint grid; NRHP-Overture
    join must…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002420.py
model_file: models/montana/granite/models-by-gers/99cd4f11-ad61-42a2-b936-38fc0054de86.gltf
index: models/montana/granite/index.yaml
---

# 80002420 — Granite County Jail

Kearney St., Philipsburg, Granite County, Montana.

Status **finished**. GERS `99cd4f11-ad61-42a2-b936-38fc0054de86`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002420.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The east portion of the building has two stories while the west section is one-storied
- The building has a hip-roof with wood shingles and a small decorative gable on the higher portion
- medieval-appearing square tower about 45 feet high above the entry portico
- small projecting square turrets with pyramidal roofs at its four corners
- large brick semi-circular arch over the entrance
- horizontal stone panel with the carved word "Jail"

## Footprint mismatch

MAJOR: GERS building 99cd4f11-ad61-42a2-b936-38fc0054de86 is named 'Granite County Courthouse' in Overture (manifest confidence low/provisional) - the courthouse across the street, not the jail; its 28x30m notched polygon and 9.98/17.67m heights are not the jail. Evidence-form model (~22x11m, tower 13.7m=45ft text) sculpted at footprint centroid aligned to footprint grid; NRHP-Overture join must be redone before map placement.

## Gaps

- Footprint/join wrong building (courthouse) - see footprintMismatch
- Plan dimensions estimated from photo proportion (no dimensions in text)
- Hillside/retaining wall not modeled
- JAIL 1896 lettering blank stone panel
- Rear porch (p.3) omitted/simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml._
