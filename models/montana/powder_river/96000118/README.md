---
nrhp_ref: '96000118'
nrhp_refs_all:
- '96000118'
name: Cross Ranch Headquarters
state: montana
county: Powder River
county_slug: powder_river
city: Broadus
address: E of MT 59, roughly 26 mi. S of Broadus
gers_id: 59d8f92a-f730-4867-8244-103ac14f91b7
status: finished
publishable: true
held_reason: null
lon: -105.32022604
lat: 45.09506722
eave_height_m: 5.0
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000118
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Significant: single ML polygon 8.0x19.4m matches lodge porch-inclusive length (62ft=18.9m)
    but narrower than porch-inclusive width (34ft=10.4m), and covers neither cookhouse nor bunkhouse.
    Model is Biddle Lodge only at evidence dimensions centred on footprint; other two contributing buildings
    omitted for lack of joined footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/96000118.py
model_file: models/montana/powder_river/models-by-gers/59d8f92a-f730-4867-8244-103ac14f91b7.gltf
index: models/montana/powder_river/index.yaml
anchor:
  lon: -105.32022604
  lat: 45.09506722
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000025b1a4dc7d545ac036d5496c2d8c4640129c9f877f545ac0bf8a42812d8c4640b3aa6faa7f545ac051e740c5278c4640c5bf74ff7d545ac05df11eb1278c464025b1a4dc7d545ac036d5496c2d8c4640
  bbox:
  - -105.3202921
  - 45.0949613
  - -105.320182
  - 45.0951387
  index_anchor_offset_m: 2.09
---

# 96000118 — Cross Ranch Headquarters

E of MT 59, roughly 26 mi. S of Broadus, Broadus, Powder River County, Montana.

Status **finished**. GERS `59d8f92a-f730-4867-8244-103ac14f91b7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000118.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- lodge is a two story log home eighteen feet wide and forty-six feet long
- eight foot wide porch wraps around the entire structure
- gable roof extends to shelter the porch, giving the roof line a gable-on-hip appearance
- constructed of 12" pine logs
- nailed to vertical supports at approximately eight foot intervals to create eighteen foot high walls (piece-sur-piece construction)
- one three foot eight inch wide entry door midway on the east side

## Footprint mismatch

Significant: single ML polygon 8.0x19.4m matches lodge porch-inclusive length (62ft=18.9m) but narrower than porch-inclusive width (34ft=10.4m), and covers neither cookhouse nor bunkhouse. Model is Biddle Lodge only at evidence dimensions centred on footprint; other two contributing buildings omitted for lack of joined footprint.

## Gaps

- Only Biddle Lodge modeled: cookhouse (18x50ft) and bunkhouse (18x40ft) have no joined GERS footprint; placing them would fabricate spacing - flagged, not modeled.
- Ridge 8.7m photo proportion; wall/eave 5.49m = 18ft text; Overture default 5.0m superseded.
- Log round-side profile represented by clapboard-course texture + vertical piece-sur-piece supports, not individual logs.
- No chimney modeled (fireplace interior SE corner; no prominent stack in photos).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
