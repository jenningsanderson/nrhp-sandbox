---
nrhp_ref: '90000655'
nrhp_refs_all:
- '90000655'
name: Marsh and Powell Funeral Home
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 224 W. Spruce St.
gers_id: d7e1f345-4f5e-4be4-a1d0-80e57da1c56f
status: finished
publishable: true
held_reason: null
lon: -113.99519516666666
lat: 46.8751355
eave_height_m: 4.97
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000655
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Moderate: diagonal Overture polygon (~15m SW front x ~35m deep, SE notch) used
    as envelope; main 2-story block + 1-story rear wing split at the SE notch/porte-cochere court is interpretation
    of S7+photo p.3, wing width/offset approximate.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000655.py
model_file: models/montana/missoula/models-by-gers/d7e1f345-4f5e-4be4-a1d0-80e57da1c56f.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99519516666666
  lat: 46.8751355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000900000035b56cadaf7f5cc01ab3db1d08704740f8a75489b27f5cc019dbb5ce09704740f684db90b57f5cc047228f3b007047406f206e98b27f5cc0a702ee79fe6f4740edd1c034b17f5cc04c91d7de027047404daf8339b07f5cc0641b5d4a02704740d6500f76af7f5cc04be7c3b3047047403be5d18db07f5cc0d45405590570474035b56cadaf7f5cc01ab3db1d08704740
  bbox:
  - -113.9954569
  - 46.8749535
  - -113.9950843
  - 46.8752993
  index_anchor_offset_m: 4.39
---

# 90000655 — Marsh and Powell Funeral Home

224 W. Spruce St., Missoula, Missoula County, Montana.

Status **finished**. GERS `d7e1f345-4f5e-4be4-a1d0-80e57da1c56f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000655.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, two-story, polychrommatic brick commercial building with a two-story Neoclassical style pavilion and quoined corners
- sheet metal crown cornice over a six-tiered polychrome header and stretcher belt course
- first floor has three wood frame, three-part "cottage" windows
- monumental wood, two-story pavilion has a pedimented gable roof with a molded crown cornice with dentilation
- large Doric order support columns rest on square concrete plinths
- east side of the rear of the addition has a large, porte-cochere consisting of three, square, brick support posts

## Footprint mismatch

Moderate: diagonal Overture polygon (~15m SW front x ~35m deep, SE notch) used as envelope; main 2-story block + 1-story rear wing split at the SE notch/porte-cochere court is interpretation of S7+photo p.3, wing width/offset approximate.

## Gaps

- Height: Overture 4.97m rejected (2 stories + pediment); cornice 7.7m/pediment 10.3m by photo proportion, not surveyed.
- Polychromatic brick represented as single red-brown + light quoins/belts; individual polychrome patterning not modeled.
- Sign lettering represented as blank panel; glass-block sidelights as light panels.
- NW/rear fenestration partly inferred from S7 text (no NW/rear photo).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
