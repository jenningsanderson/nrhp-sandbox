---
nrhp_ref: '86000686'
nrhp_refs_all:
- '86000686'
name: US Post Office--Miles City Main
state: montana
county: Custer
county_slug: custer
city: Miles City
address: 106 N. Seventh St.
gers_id: aca5bd77-a45d-41cc-8bfc-b007fe6356e7
status: finished
publishable: true
held_reason: null
lon: -105.84980106666666
lat: 46.4078853
eave_height_m: 5.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000686.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000686.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000686
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint near-rectangle 27.65x22.09m (minor rear-edge kink ignored) includes original
    + 1967 rear addition (split at v=+3.6 inferred from 4-bay sides/photos); vestibule and north loading
    platform project beyond footprint per text/photo. No Overture height; generic 5.0m rejected, parapet
    10.0m photo ratio - flagged.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000686.py
model_file: models/montana/custer/models-by-gers/aca5bd77-a45d-41cc-8bfc-b007fe6356e7.gltf
index: models/montana/custer/index.yaml
anchor:
  lon: -105.84980106666666
  lat: 46.4078853
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000006000000f14174ad62765ac0bfa7284d3934474054e1cff066765ac0d24c9c813634474002a72d6464765ac035fd231d2f3447409f07d22060765ac02258b0e831344740d4145c0762765ac00d1d966137344740f14174ad62765ac0bfa7284d39344740
  bbox:
  - -105.850033
  - 46.4076878
  - -105.8496172
  - 46.4079987
  index_anchor_offset_m: 5.01
---

# 86000686 — US Post Office--Miles City Main

106 N. Seventh St., Miles City, Custer County, Montana.

Status **finished**. GERS `aca5bd77-a45d-41cc-8bfc-b007fe6356e7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000686.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story reinforced brick structure with a full basement and flat roof
- well-preserved example of the Second Renaissance Revival design
- Buff-colored brick faces the exterior facades with detailing provided by limestone
- front facade is symmetrical, divided into five bays, and terminated by a balustraded parapet atop a molded cornice with block modillions
- paired flat brick pilasters dividing the round-arched window bays and centered entry bay
- Smaller, flat-arched paired windows corresponding to the first floor bays are used in the second story

## Footprint mismatch

Footprint near-rectangle 27.65x22.09m (minor rear-edge kink ignored) includes original + 1967 rear addition (split at v=+3.6 inferred from 4-bay sides/photos); vestibule and north loading platform project beyond footprint per text/photo. No Overture height; generic 5.0m rejected, parapet 10.0m photo ratio - flagged.

## Gaps

- Transom lettering ('U.S. Post Office' / address panel) not modeled.
- Original/addition depth split and rear-of-original paired windows inferred.
- Basement grilles from photos; interior/travertine not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
