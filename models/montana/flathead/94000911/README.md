---
nrhp_ref: '94000911'
nrhp_refs_all:
- '94000911'
name: Sauser--Mercord Building
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 223--240 Main St.
gers_id: dd7cf471-aee4-4a99-8f8c-65083a775450
status: finished
publishable: true
held_reason: null
lon: -114.3130001
lat: 48.194927983333336
eave_height_m: 5.68
total_height_m: 8.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000911.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000911.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000911
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Overture footprint 41.8x15.3m: east short edge 15.3m matches front width in photos,
    but 41.8m depth likely merges rear lots/additions. Model allocates 29m main block + 11.5m 1-story
    rear addition inside it; depth split inferred. Overture height 5.68m rejected for two tall commercial
    stories; parapet 8.6m by facade proportion.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000911.py
model_file: models/montana/flathead/models-by-gers/dd7cf471-aee4-4a99-8f8c-65083a775450.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.3130001
  lat: 48.194927983333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000006000000959a3dd00a945cc0b5e1b034f0184840525447d801945cc0f568aa27f31848404c4cbca802945cc02eb76a8df71848403c4f3c670b945cc04d66bcadf41848408f92b2a00b945cc0ee2f719af4184840959a3dd00a945cc0b5e1b034f0184840
  bbox:
  - -114.3132097
  - 48.1948305
  - -114.3126126
  - 48.1950547
  index_anchor_offset_m: 6.8
---

# 94000911 — Sauser--Mercord Building

223--240 Main St., Kalispell, Flathead County, Montana.

Status **finished**. GERS `dd7cf471-aee4-4a99-8f8c-65083a775450`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000911.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story brick Sauser-Mercord Building is actually two separate buildings constructed in 1901 (south) and 1925 (north)
- same projecting cornice with dentils, some corbeled brickwork under the cornice
- slightly arched windows with concrete sills
- rough-dressed stone pilasters on each side of the front elevation
- rear addition, added in the 1950s or 1960s, was built so that a second floor could be added, but it is still a one-story addition
- large painted signs advertising Sherman's undertaking business

## Footprint mismatch

Overture footprint 41.8x15.3m: east short edge 15.3m matches front width in photos, but 41.8m depth likely merges rear lots/additions. Model allocates 29m main block + 11.5m 1-story rear addition inside it; depth split inferred. Overture height 5.68m rejected for two tall commercial stories; parapet 8.6m by facade proportion.

## Gaps

- Main/rear-addition depth split inside 41.8m footprint inferred
- Sign lettering omitted (blank sign panels)
- Painted ghost sign on side wall simplified to light panel

## Judge / review summary

_No judge/review summary recorded in index.yaml._
