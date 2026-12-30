---
nrhp_ref: '82003175'
nrhp_refs_all:
- '82003175'
name: Milwaukee Depot
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 250 Station Dr.
gers_id: 147b0363-d075-47c6-a447-83269d2b36b2
status: finished
publishable: true
held_reason: null
lon: -113.99845433636364
lat: 46.86758690909091
eave_height_m: 8.69
total_height_m: 17.78
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003175
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Merged polygon: Overture/OSM footprint combines depot+baggage+connector in one
    simplified polygon (64.7m long in local frame); model splits it into the three documented volumes
    (depot 28.6x13.4m east, baggage 23.2x8.5m west offset SW, connector between) matching S7 dimensions.
    Towers undelineated in polygon, placed on north/track facade per Photos pp.1,3.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003175.py
model_file: models/montana/missoula/models-by-gers/147b0363-d075-47c6-a447-83269d2b36b2.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99845433636364
  lat: 46.86758690909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000ae5d7fb7e57f5cc076ff58880e6f4740a26aaadde57f5cc034b4a61e0e6f47403c293861e77f5cc02ef136250f6f474016e2ec31ec7f5cc03e50b868126f4740690bbe1fed7f5cc09917bbd80f6f47408f52094fe87f5cc088b839950c6f4740f5937bcbe67f5cc08f7ba98e0b6f4740b35c363ae77f5cc0ef13515d0a6f4740ec70cf4ee17f5cc050148d5a066f4740e77118ccdf7f5cc0d7ff94850a6f4740ae5d7fb7e57f5cc076ff58880e6f4740
  bbox:
  - -113.9988479
  - 46.8673814
  - -113.9980345
  - 46.8677493
  index_anchor_offset_m: 9.29
---

# 82003175 — Milwaukee Depot

250 Station Dr., Missoula, Missoula County, Montana.

Status **finished**. GERS `147b0363-d075-47c6-a447-83269d2b36b2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003175.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- depot is basically a two-story building while the baggage building is one-story
- measure 94' x 44' and 76' x 28' respectively
- second floor fenestration consists of a rounded arch window band
- taller tower rises to an elegant height of approximately 5 stories while the shorter to an approximate height of 3 stories
- addition of eight mini-Romanesque windows (two per side)
- gable roofed addition which connects the depot and baggage building

## Footprint mismatch

Merged polygon: Overture/OSM footprint combines depot+baggage+connector in one simplified polygon (64.7m long in local frame); model splits it into the three documented volumes (depot 28.6x13.4m east, baggage 23.2x8.5m west offset SW, connector between) matching S7 dimensions. Towers undelineated in polygon, placed on north/track facade per Photos pp.1,3.

## Gaps

- Tower plan dimensions/positions inferred from photos; OSM polygon does not delineate towers
- Hip ridge 11.0m and short-tower 12.68m by photo proportion, not measured
- Modillion eave detail represented as band only
- Interior, guardrail, planters not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
