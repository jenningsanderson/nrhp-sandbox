---
nrhp_ref: '100010714'
nrhp_refs_all:
- '100010714'
name: Westgate Village Shopping Center
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 1003, 1005, 1007, 1009, 1011 West College Street
gers_id: 9af13e6a-89ea-4a2f-856b-91b617f473fe
status: finished
publishable: true
held_reason: null
lon: -111.05119305999999
lat: 45.67145626
eave_height_m: 5.0
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010714
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: true
  footprint_mismatch: 'MAJOR: Overture footprint 6.8x21.7m is only a slice of the building vs evidence
    form 108ft1.5in x 61ft (32.9x18.6m). Sculpted full five-unit evidence form centred on footprint centroid,
    south facade to West College St; footprint replacement would misplace/shrink building.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100010714.py
model_file: models/montana/gallatin/models-by-gers/9af13e6a-89ea-4a2f-856b-91b617f473fe.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.05119305999999
  lat: 45.67145626
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000023c9625147c35bc0c16158b4efd5464071df0fe445c35bc0c16158b4efd5464071df0fe445c35bc09a2bde23f6d5464023c9625147c35bc09a2bde23f6d5464023c9625147c35bc0c16158b4efd54640
  bbox:
  - -111.0512279
  - 45.6713777
  - -111.0511408
  - 45.6715741
  index_anchor_offset_m: 2.28
---

# 100010714 — Westgate Village Shopping Center

1003, 1005, 1007, 1009, 1011 West College Street, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `9af13e6a-89ea-4a2f-856b-91b617f473fe`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010714.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- five-unit, simple rectangular plan, one-story building with flat, built-up roof
- approximately 108 ft. 1 1/2 in. east-west by 61 ft. north-south, with a full length projecting flat-roof covering a concrete walkway along the south facade
- roof covering the walkway projects 7 ft. 6 in. from the front (south) wall of the building
- walkway roof is supported by nine 6 in. by 6 in. wood posts
- roof is built at two elevations, one approximately 20 in. higher, covers units 1003 and 1005
- low brick wall beneath the large, fixed windows

## Footprint mismatch

MAJOR: Overture footprint 6.8x21.7m is only a slice of the building vs evidence form 108ft1.5in x 61ft (32.9x18.6m). Sculpted full five-unit evidence form centred on footprint centroid, south facade to West College St; footprint replacement would misplace/shrink building.

## Gaps

- NPS PDFs Unknown Asset; nomination Section 7 read via Bozeman WebLink 2024 NR form + historicmt.org photo viewed
- MAJOR footprint mismatch (see footprintMismatch); provisional match in manifest
- Heights estimated (lower roof 4.2, east roof 4.7 = +20in per text, sign top 7.05); manifest area-default not used
- Sign lettering omitted (blank roof frames + pole sign panel); louvered sunshades (removed, text) not modelled; brick base uses wall material (trim is fixed cream)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
