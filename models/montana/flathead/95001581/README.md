---
nrhp_ref: '95001581'
nrhp_refs_all:
- '95001581'
name: West Entrance Station
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Going-to-the-Sun Rd., near West Glacier, Glacier NP
gers_id: cf0ac32a-bfb8-47f8-9294-265bcb86f37d
status: finished
publishable: true
held_reason: null
lon: -113.98763614285714
lat: 48.506412242857145
eave_height_m: 3.2
total_height_m: 5.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001581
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
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95001581.py
model_file: models/montana/flathead/models-by-gers/cf0ac32a-bfb8-47f8-9294-265bcb86f37d.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.98763614285714
  lat: 48.506412242857145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000004b7265f5337f5cc0dc0b7151d240484073ce99fe367f5cc035ad5e8fd34048400dc17119377f5cc0f9669b1bd34048408ab1a778377f5cc0d6f21483d14048406255736f347f5cc07e512745d0404840b6e0a018347f5cc0355772bad14048404b7265f5337f5cc0dc0b7151d2404840
  bbox:
  - -113.9877607
  - 48.5063559
  - -113.9875463
  - 48.5064563
  index_anchor_offset_m: 1.21
---

# 95001581 — West Entrance Station

Going-to-the-Sun Rd., near West Glacier, Glacier NP, West Glacier, Flathead County, Montana.

Status **finished**. GERS `cf0ac32a-bfb8-47f8-9294-265bcb86f37d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001581.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single-story wood-frame building largely faced with native, regular-coursed, weather-faced ashlar
- The log-frame gable roof extends 16 feet to either side to shelter vehicle bays located on each end of the building
- Pairs of large (13" diam.) log posts support these roof extensions
- central stone-faced chimney and exposed purlin and rafter ends
- The two additions are sided with board and batten
- 'West Entrance' signs are located above both one-light windows within the central component

## Gaps

- Oval planting beds, flagpole and road island are landscape, excluded
- Interior photos pp.7,9,11 viewed, not modeled
- Sign boards modeled without lettering
- Roof ridge height photo-estimated; eave 3.2m from manifest overture-floors

## Judge / review summary

_No judge/review summary recorded in index.yaml._
