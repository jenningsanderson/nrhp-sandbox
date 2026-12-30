---
nrhp_ref: '79001402'
nrhp_refs_all:
- '79001402'
name: Bozeman Carnegie Library
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 35 N. Bozeman Ave.
gers_id: 574c7517-1bff-4bc1-9d06-0c8f35cc3d93
status: finished
publishable: true
held_reason: null
lon: -111.03463093999999
lat: 45.680148859999996
eave_height_m: 7.01
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001402.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001402.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001402
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Simplified footprint: OSM/Overture 14.1x21.2m rectangle does not capture modified
    Greek-cross plan, west half-octagon apse, or east portico. Cross massing sculpted inside that bbox
    (apse to west edge, portico columns inside east edge); entry steps and north basement-entry projection
    protrude ~1m past traced outline.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001402.py
model_file: models/montana/gallatin/models-by-gers/574c7517-1bff-4bc1-9d06-0c8f35cc3d93.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03463093999999
  lat: 45.680148859999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000b9a5d59038c25bc0dcb694980cd74640afbe709d35c25bc059349d9d0cd746402c3c79a235c25bc073918ce612d746403623de9538c25bc0f61384e112d74640b9a5d59038c25bc0dcb694980cd74640
  bbox:
  - -111.0347037
  - 45.6800719
  - -111.0345224
  - 45.6802643
  index_anchor_offset_m: 2.54
---

# 79001402 — Bozeman Carnegie Library

35 N. Bozeman Ave., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `574c7517-1bff-4bc1-9d06-0c8f35cc3d93`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001402.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- FACING EAST ONTO N. BOZEMAN
- MAIN FLOOR IS RAISED ABOUT SIX FEET ABOVE GRADE
- ROCK-FACED ASHLAR SANDSTONE EXTENDS ABOVE THE FINISHED GRADE
- QUOINS OF LIGHT, ALMOST WHITE, BRICK
- FOUR ROMAN DORIC COLUMNS SUPPORT A TRIANGULAR PEDIMENT
- MODIFIED GREEK CROSS SHAPE WITH AN EAST-WEST AXIS; WEST ARM HALF OF AN OCTAGON

## Footprint mismatch

Simplified footprint: OSM/Overture 14.1x21.2m rectangle does not capture modified Greek-cross plan, west half-octagon apse, or east portico. Cross massing sculpted inside that bbox (apse to west edge, portico columns inside east edge); entry steps and north basement-entry projection protrude ~1m past traced outline.

## Gaps

- Greek-cross/apse/portico massing sculpted inside simplified Overture rectangle (see footprintMismatch); wing/arm proportions estimated from photos
- Tower top 12.2m + finial 12.7m and chimney 11.95m by photo proportion; Overture total 13.27m not matched exactly
- Carved CARNEGIE LIBRARY pediment plaque modeled as blank panel
- South wing windows mirrored from north (unphotographed); north basement tunnel simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml._
