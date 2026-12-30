---
nrhp_ref: '94000869'
nrhp_refs_all:
- '94000869'
name: Alexander and Busey Houses
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 106 and 112 Fifth Ave. W.
gers_id: 8c7eb205-c7a0-4d40-b872-a47d8c34c49c
status: finished
publishable: true
held_reason: null
lon: -114.32054000000001
lat: 48.1968034
eave_height_m: 4.03
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000869
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000869.py
model_file: models/montana/flathead/models-by-gers/8c7eb205-c7a0-4d40-b872-a47d8c34c49c.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.32054000000001
  lat: 48.1968034
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000011aad4ec81945cc0ec866d8b32194840c72de6e786945cc0abcb2901311948407aaa436e86945cc0ee224c512e194840c426327381945cc02fde8fdb2f19484011aad4ec81945cc0ec866d8b32194840
  bbox:
  - -114.320734
  - 48.196726
  - -114.320401
  - 48.196855
  index_anchor_offset_m: 2.49
---

# 94000869 — Alexander and Busey Houses

106 and 112 Fifth Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `8c7eb205-c7a0-4d40-b872-a47d8c34c49c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000869.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Alexander House has a hipped roof covered with composition shingles
- gabled wall dormers on the north and south, a front-gabled wing, and a wrap-around porch with a pedimented entry
- front porch originally extended almost to the north end of the front; it has been reduced in size since 1956
- clapboard siding with decorative wood shingles in the dormers, exposed rafter tails, and turned porch supports with scrollwork
- projecting bay window on the south
- second floor flares out slightly

## Gaps

- FOOTPRINT MISMATCH: single Overture/OSM rectangle 23.15x9.32m, low-confidence provisional join; cannot be either house alone. Both mirror houses sculpted side-by-side along its long axis, front on long south edge; street orientation and 106/112 end assignment inferred - join needs coordinator review.
- Heights eave 6.3m/ridge 8.9m from 2 stories + photos; Overture height 4.03m conflicts (stories-vs-height) and was not used.
- Rear garage (photo p.15, text) excluded - not part of house model.
- Turned supports/scrollwork, exposed rafter tails simplified; vinyl (Busey) vs clapboard (Alexander) share one wall material.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
