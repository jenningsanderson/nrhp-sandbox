---
nrhp_ref: '97000355'
nrhp_refs_all:
- '97000355'
name: Studebaker Building
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 216 W. Main St.
gers_id: 68628902-af19-4c5c-b0de-429ed6e8f72c
status: finished
publishable: true
held_reason: null
lon: -113.99629072
lat: 46.87194638
eave_height_m: 6.5
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000355
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint 26.5m front x 39.2m deep used as-is; front is short NNE edge on W Main
    (photo/caption), not longest edge. Provisional match flagged; depth includes rear automobile service
    area per text.
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97000355.py
model_file: models/montana/missoula/models-by-gers/68628902-af19-4c5c-b0de-429ed6e8f72c.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99629072
  lat: 46.87194638
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000009df7ff71c27f5cc08f6d1970966f4740aadf3b20bf7f5cc0a85c3c17a16f47408422275dc47f5cc0e811482ea46f474040b15fc1c77f5cc04ca02d8c996f47409df7ff71c27f5cc08f6d1970966f4740
  bbox:
  - -113.9965671
  - 46.8717785
  - -113.9960404
  - 46.8721979
  index_anchor_offset_m: 4.75
---

# 97000355 — Studebaker Building

216 W. Main St., Missoula, Missoula County, Montana.

Status **finished**. GERS `68628902-af19-4c5c-b0de-429ed6e8f72c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000355.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, two-story, masonry, vernacular commercial building, the Studebaker Building has a flat roof, corner crenelated parapet
- front facade of the building is stretcher bond high-fire brick, with four second-story bays and four first-floor bays
- second-story windows are four sets of three-part fixed industrial steel-frame windows with 12 (3x4) lights in each part
- first and second stories are separated by an inset stretcher polychrome panel running the length of the front facade
- west side of the second story has a row of wood-frame, double-hung windows with header relief arches
- centered, wood-frame entryway

## Footprint mismatch

Footprint 26.5m front x 39.2m deep used as-is; front is short NNE edge on W Main (photo/caption), not longest edge. Provisional match flagged; depth includes rear automobile service area per text.

## Gaps

- Manifest match is provisional (medium confidence) - identity/footprint not independently reverified
- Text says west-end garage door; photo p.3 shows garage at left (ESE) end and crenelated corner at right (WNW) - photo followed, conflict flagged
- Front faces NNE (W Main frontage); captions say looking SE, approximate
- Polychrome brick panels rendered as plain trim bands; exact polychrome pattern unknown from B/W photos
- Adjoining 1-story buildings and rear annex/gabled wall in photos not modeled
- Heights by photo proportion (no dimensions in text); Overture height absent

## Judge / review summary

_No judge/review summary recorded in index.yaml._
