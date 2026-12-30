---
nrhp_ref: '95001568'
nrhp_refs_all:
- '95001568'
name: Goathaunt Bunkhouse
state: montana
county: Glacier
county_slug: glacier
city: St. Mary
address: S end of Waterton Lake, Glacier NP
gers_id: 649d0264-1cee-4d51-a286-02e760036b35
status: finished
publishable: true
held_reason: null
lon: -113.89892064
lat: 48.96085486
eave_height_m: 5.0
total_height_m: 4.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001568
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon 22.7x11.0m is far larger than this small bunkhouse (nominated
    boundary ~30x30ft) - apparently merged with/offset toward the neighbouring boathouse area. Evidence
    cabin 7.6x4.6m sculpted centred on polygon long axis (ridge NE-SW, matching photo view directions
    NW/SW); rest of polygon left empty. Exact position within polygon unverified.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95001568.py
model_file: models/montana/glacier/models-by-gers/649d0264-1cee-4d51-a286-02e760036b35.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.89892064
  lat: 48.96085486
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000001b46e63686795cc0839c9c46ff7a484061037d7d88795cc09b7c0e87007b4840bfa6bd778a795cc04a969350fa7a484079e9263188795cc0c875f810f97a48401b46e63686795cc0839c9c46ff7a4840
  bbox:
  - -113.8990764
  - 48.9607259
  - -113.8988168
  - 48.9609536
  index_anchor_offset_m: 2.53
---

# 95001568 — Goathaunt Bunkhouse

S end of Waterton Lake, Glacier NP, St. Mary, Glacier County, Montana.

Status **finished**. GERS `649d0264-1cee-4d51-a286-02e760036b35`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001568.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- small one-story wood-frame building has a simple rectangular footprint and is constructed on a concrete-pier foundation
- Board-and-batten siding covers the upper reaches; six courses of horizontal lapped siding cover the lower reaches
- Tar paper covers the side-gable roof; exposed rafter ends and a metal vent in the south (rear) gable slope
- Front elevation: offset vertical-plank door, flanked to the west by a six-over-six double-hung window; rear and side elevations each contain a six-over-six window
- Only remnants of the original dark brown finish remain

## Footprint mismatch

MAJOR: Overture polygon 22.7x11.0m is far larger than this small bunkhouse (nominated boundary ~30x30ft) - apparently merged with/offset toward the neighbouring boathouse area. Evidence cabin 7.6x4.6m sculpted centred on polygon long axis (ridge NE-SW, matching photo view directions NW/SW); rest of polygon left empty. Exact position within polygon unverified.

## Gaps

- Cabin dimensions/heights by photo proportion (7.6x4.6m, eave 2.65m, ridge 4.15m, vent 4.35m); manifest total 7.85m rejected - flagged
- Position centred in oversized polygon is approximate - see footprintMismatch
- Leaning panel/vegetation in photo are debris/setting, not modeled; interior not evaluated in nomination

## Judge / review summary

_No judge/review summary recorded in index.yaml._
