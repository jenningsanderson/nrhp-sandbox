---
nrhp_ref: '86003693'
nrhp_refs_all:
- '86003693'
name: Mount Brown Fire Lookout
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Off Rt. 1 near Snyder Lake
gers_id: c82beaa9-d4c8-4ba6-b75b-d22085221cd2
status: finished
publishable: true
held_reason: null
lon: -113.83374144999999
lat: 48.62881633333333
eave_height_m: 6.4
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003693.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003693.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003693
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint 4.8x4.6m approx cab+catwalk edge; catwalk modeled 5.7m square
    per photo proportion extends ~0.45m beyond polygon each side. NRHP dimensions (14ft cab, 10ft tower)
    govern over Overture floors-derived 6.4m total.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86003693.py
model_file: models/montana/flathead/models-by-gers/c82beaa9-d4c8-4ba6-b75b-d22085221cd2.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.83374144999999
  lat: 48.62881633333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000006000000b39b74b65b755cc0ef9de2827d504840711c78b55c755cc0a2a476757d5048400ce13dac5c755cc0550d67237c504840546529a35b755cc0a306d3307c5048408400cfac5b755cc0ef9de2827d504840b39b74b65b755cc0ef9de2827d504840
  bbox:
  - -113.8337835
  - 48.6287884
  - -113.8337181
  - 48.6288303
  index_anchor_offset_m: 1.04
---

# 86003693 — Mount Brown Fire Lookout

Off Rt. 1 near Snyder Lake, West Glacier, Flathead County, Montana.

Status **finished**. GERS `c82beaa9-d4c8-4ba6-b75b-d22085221cd2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003693.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, frame structure with clapboard siding, measuring 196 square feet on each of its two floors
- standard, wood frame, 14x14-ft. house set on a 10-ft. tower with catwalk
- second floor is surrounded with a frame catwalk
- large multi-light awning windows dominated all four elevations
- basement storage area, created by the elevated construction

## Footprint mismatch

Minor: footprint 4.8x4.6m approx cab+catwalk edge; catwalk modeled 5.7m square per photo proportion extends ~0.45m beyond polygon each side. NRHP dimensions (14ft cab, 10ft tower) govern over Overture floors-derived 6.4m total.

## Gaps

- Door face (south cab / south basement) inferred; photo does not show door
- Rock summit, X-braced corner legs over slope not modeled (flat base)
- Roof material cedar shingle originally; modeled plain dark hip

## Judge / review summary

_No judge/review summary recorded in index.yaml._
