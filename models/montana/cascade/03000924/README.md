---
nrhp_ref: 03000924
nrhp_refs_all:
- 03000924
name: Union Bethel African Methodist Episcopal Church
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 916 Fifth Ave. S
gers_id: 5560b269-83f6-4b44-aa5f-702b45500cd2
status: finished
publishable: true
held_reason: null
lon: -111.2910908
lat: 47.499516799999995
eave_height_m: 5.89
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000924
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
  footprint_mismatch: 'Minor: rectangular GERS polygon (11.1x14.1m) has no tower projection notch; model
    places nave y-7.1..5.4 and tower y5.4..7.1 inside the polygon, entry steps project north beyond it
    as in photos.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/03000924.py
model_file: models/montana/cascade/models-by-gers/5560b269-83f6-4b44-aa5f-702b45500cd2.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.2910908
  lat: 47.499516799999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000bf0e9c33a2d25bc066101fd8f1bf4740bf0e9c33a2d25bc0392861a6edbf47408544dac69fd25bc0392861a6edbf47408544dac69fd25bc066101fd8f1bf4740bf0e9c33a2d25bc066101fd8f1bf4740
  bbox:
  - -111.29115
  - 47.49944
  - -111.291002
  - 47.499568
  index_anchor_offset_m: 1.8
---

# 03000924 — Union Bethel African Methodist Episcopal Church

916 Fifth Ave. S, Great Falls, Cascade County, Montana.

Status **finished**. GERS `5560b269-83f6-4b44-aa5f-702b45500cd2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000924.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- tall, one-story, rectangular, wooden structure with brick veneer that is sheltered by a steep gable roof
- square, projecting, brick vestibule that is centered and extends upward to a bell tower
- bell house is surfaced with unpainted, wooden shingles
- tall shingled spire, replete with finial, which is of tapered, octagonal form above and transitions to a square, flared base
- gable end walls of the church are minimally parapeted and are capped with cast stone coping
- single crowstep occurs at each lower corner of the gable walls

## Footprint mismatch

Minor: rectangular GERS polygon (11.1x14.1m) has no tower projection notch; model places nave y-7.1..5.4 and tower y5.4..7.1 inside the polygon, entry steps project north beyond it as in photos.

## Gaps

- Ridge 10.3m / spire finial 16.8m are photo-proportion estimates; eave 5.9m kept from Overture ML, generic total 8.15m rejected (below bell house)
- Textured golden replacement glass + expanded-metal screens not modeled; windows dark accent
- Ornate bell-house brackets suggested by small blocks; cornerstone lettering omitted
- Basement north windows/door largely hidden behind entry steps

## Judge / review summary

_No judge/review summary recorded in index.yaml._
