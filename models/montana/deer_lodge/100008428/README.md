---
nrhp_ref: '100008428'
nrhp_refs_all:
- '100008428'
name: Driver’s Saloon and Café
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 104-106 East Commercial Ave.
gers_id: ad4d1ef3-2020-4ea5-9a7d-ea8a54084170
status: finished
publishable: true
held_reason: null
lon: -112.9521458
lat: 46.130345160000005
eave_height_m: 5.0
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008428.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008428.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008428
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is a 39.3x6.7m merged commercial row (named Celtic House
    Inn); nominated Starr Block is 50x25ft (15.24x7.62m). Model is east 15.24m of row at 6.7m depth, rear
    storage/lean-to protrude NE beyond polygon. Adjoining Copinus/Ida block not modeled.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100008428.py
model_file: models/montana/deer_lodge/models-by-gers/ad4d1ef3-2020-4ea5-9a7d-ea8a54084170.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.9521458
  lat: 46.130345160000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000d4efc2d6ec3c5cc06642dd51ad1047407b794b83ec3c5cc0414c1d3faf1047402aecfda1f43c5cc099b9c0e5b11047404dc2e0f5f43c5cc029f0a9f7af104740d4efc2d6ec3c5cc06642dd51ad104740
  bbox:
  - -112.9524512
  - 46.1302893
  - -112.9519356
  - 46.130429
  index_anchor_offset_m: 3.98
---

# 100008428 — Driver’s Saloon and Café

104-106 East Commercial Ave., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `ad4d1ef3-2020-4ea5-9a7d-ea8a54084170`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100008428.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The main volume is a rectangular (50 ft. by 25 ft.), two-story brick bearing building with a flat roof
- two commercial storefronts divided by a narrow bay
- three, round-arched window openings that hold a pair of one-over-one-light wood window sashes
- A decorative, corbelled brick cornice extends across the top of the building
- A larger 16-ft. by 22.5-ft. one-story brick lean-to storage addition

## Footprint mismatch

MAJOR: Overture footprint is a 39.3x6.7m merged commercial row (named Celtic House Inn); nominated Starr Block is 50x25ft (15.24x7.62m). Model is east 15.24m of row at 6.7m depth, rear storage/lean-to protrude NE beyond polygon. Adjoining Copinus/Ida block not modeled.

## Gaps

- NPS PDFs Unknown Asset; full nomination read from author-hosted PDF (Delia Hagen), cached text at .cache-nrhp-text/100008428.txt
- Storefront modeled in 2022 boarded condition as photographed, not original floor-to-ceiling glass
- Rear stair/landing simplified; ghost sign lettering not modeled
- Height estimated from photo; no dimensioned height in S7

## Judge / review summary

_No judge/review summary recorded in index.yaml._
