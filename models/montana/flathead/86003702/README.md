---
nrhp_ref: '86003702'
nrhp_refs_all:
- '86003702'
name: Upper Park Creek Patrol Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Jct. of Park Creek and Two Medicine Pass Trails
gers_id: acc2a5e6-9eca-4141-bfdc-77b7e2df4e43
status: finished
publishable: true
held_reason: null
lon: -113.46026212
lat: 48.41510562
eave_height_m: 5.0
total_height_m: 4.41
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003702.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003702.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003702
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture/OSM footprint 7.9x9.7m is far larger than nominated 15x18ft cabin
    + 9ft porch (5.5x7.3m overall). Model uses evidence dimensions centred in footprint, ridge N-S along
    footprint long axis, porch south (orientation inferred, not stated in nomination).'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86003702.py
model_file: models/montana/flathead/models-by-gers/acc2a5e6-9eca-4141-bfdc-77b7e2df4e43.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.46026212
  lat: 48.41510562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000006ff113c745d5cc0ddfcd016213548407156444d745d5cc0f4d60ae4233548407c9f05fc755d5cc0296096d1233548401148d3ea755d5cc013865c042135484006ff113c745d5cc0ddfcd01621354840
  bbox:
  - -113.4603262
  - 48.4150701
  - -113.4602194
  - 48.4151578
  index_anchor_offset_m: 1.21
---

# 86003702 — Upper Park Creek Patrol Cabin

Jct. of Park Creek and Two Medicine Pass Trails, West Glacier, Flathead County, Montana.

Status **finished**. GERS `acc2a5e6-9eca-4141-bfdc-77b7e2df4e43`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003702.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- log cabin measuring 15x18' with a 9' porch overhang
- logs are lap-notched with sapling chinking and square-cut crowns
- gable roof is covered with corrugated metal and has log purlins
- replacing corrugated metal roofing with wood shingles, replacing metal window bands with heavy shutters
- Rock slabs also cover the porch floor
- door constructed of a double layer of 5" vertical planks

## Footprint mismatch

MAJOR: Overture/OSM footprint 7.9x9.7m is far larger than nominated 15x18ft cabin + 9ft porch (5.5x7.3m overall). Model uses evidence dimensions centred in footprint, ridge N-S along footprint long axis, porch south (orientation inferred, not stated in nomination).

## Gaps

- Footprint oversize (see footprintMismatch); orientation inferred from footprint elongation
- Heights by photo proportion; manifest area-default 5.0/6.53m rejected for one-room cabin
- 1985 photos show corrugated metal roof/metal window bands; model follows 1986-87 reconstruction text (wood shingles, heavy shutters)
- Front-east window placement inferred (obscured by firewood stack in photo p.1); firewood is movable and not modeled
- Rear window inferred; no rear photo

## Judge / review summary

_No judge/review summary recorded in index.yaml._
