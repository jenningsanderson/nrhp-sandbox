---
nrhp_ref: '87001800'
nrhp_refs_all:
- '87001800'
name: Bozeman Armory
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 24 W. Mendenhall
gers_id: a88127c3-7951-4e90-bdd4-3801c7a0b8bc
status: finished
publishable: true
held_reason: null
lon: -111.03808491666666
lat: 45.68004513333333
eave_height_m: 29.5
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001800.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001800.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001800
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: footprint 40.0x36.4m vs nomination 128x108ft (39.0x32.9m) -- depth ~3.5m
    deeper than stated; traced OSM outline used as-is. Height mismatch is major and flagged in gaps (Overture
    29.5m rejected).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001800.py
model_file: models/montana/gallatin/models-by-gers/a88127c3-7951-4e90-bdd4-3801c7a0b8bc.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03808491666666
  lat: 45.68004513333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 0103000000010000000600000095bc958073c25bc0c159a54f06d74640522ee8186bc25bc08098295206d746407cad951a6bc25bc0ebb3b92011d746401ac4622f6fc25bc056f4e21f11d74640bf3b438273c25bc02d75351e11d7464095bc958073c25bc0c159a54f06d74640
  bbox:
  - -111.0383001
  - 45.6798801
  - -111.0377867
  - 45.6802102
  index_anchor_offset_m: 3.23
---

# 87001800 — Bozeman Armory

24 W. Mendenhall, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `a88127c3-7951-4e90-bdd4-3801c7a0b8bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001800.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached two story commercial building is a reinforced, cast concrete structure
- central entrance oriented toward West Mendenhall Street is flanked by massive concrete piers
- vertical 9-light, metal sash windows set at the daylight basement level
- sets of 12-light, double metal casements with 12-light transoms on the first and second level
- north section of the building has a flat roof while the roof of the south half is a barrel vault
- chevrons and decorative elements of the facade

## Footprint mismatch

Minor: footprint 40.0x36.4m vs nomination 128x108ft (39.0x32.9m) -- depth ~3.5m deeper than stated; traced OSM outline used as-is. Height mismatch is major and flagged in gaps (Overture 29.5m rejected).

## Gaps

- HEIGHT OVERRIDE: Overture height 29.5m rejected as impossible for 2 stories+basement (29.5ft=9.0m suggests feet/metres mix-up); parapet 9.3m, centre bay 10.6m, vault crown 10.45m by photo proportion
- South/east drill-hall window pattern inferred (only north+west photographed); vault springing/crown inferred
- Flagpole and later entrance sign in photo not modeled (canopy slab only)
- Chevron panels simplified to dark V bars

## Judge / review summary

_No judge/review summary recorded in index.yaml._
