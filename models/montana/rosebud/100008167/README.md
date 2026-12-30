---
nrhp_ref: '100008167'
nrhp_refs_all:
- '100008167'
name: Poker Jim Butte Fire Lookout
state: montana
county: Rosebud
county_slug: rosebud
city: Custer Gallatin National Forest
address: FS Rd. 4801
gers_id: 50de6561-f772-4f9c-b888-01c3eed0ca24
status: finished
publishable: true
held_reason: null
lon: -106.36564539999999
lat: 45.324811
eave_height_m: 5.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008167
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: ML footprint is a 7.36x7.74m square = tower-base/cab ground projection, not a solid
    building footprint. Model legs spread 6.0m at base inside it, cab 4.57m square at 9.14m; treating
    the polygon as a solid extrusion (placeholder model) was wrong in kind.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100008167.py
model_file: models/montana/rosebud/models-by-gers/50de6561-f772-4f9c-b888-01c3eed0ca24.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.36564539999999
  lat: 45.324811
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000016dab5967975ac0fca5457d92a94640c0b167cf65975ac0fca5457d92a94640c0b167cf65975ac0f58079c894a94640016dab5967975ac0f58079c894a94640016dab5967975ac0fca5457d92a94640
  bbox:
  - -106.365683
  - 45.324783
  - -106.365589
  - 45.324853
  index_anchor_offset_m: 1.07
---

# 100008167 — Poker Jim Butte Fire Lookout

FS Rd. 4801, Custer Gallatin National Forest, Rosebud County, Montana.

Status **finished**. GERS `50de6561-f772-4f9c-b888-01c3eed0ca24`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100008167.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- sits atop a 30-foot tower and was constructed in 1955 (USFS Custer Gallatin)
- The lookout sits at 4,348 feet atop the apex of Poker Jim Butte (USFS)
- cover photo: Star trails at Poker Jim Lookout, Ashland, MT (FFLA Lookout Network, Autumn 2013)

## Footprint mismatch

ML footprint is a 7.36x7.74m square = tower-base/cab ground projection, not a solid building footprint. Model legs spread 6.0m at base inside it, cab 4.57m square at 9.14m; treating the polygon as a solid extrusion (placeholder model) was wrong in kind.

## Gaps

- NPS NOT DIGITIZED: Text and Photos PDFs both 1,965-byte 'Unknown Asset' placeholders (listed 2022); sculpted from USFS page text + FFLA Lookout Network Autumn 2013 cover photo of Poker Jim viewed, not nomination
- Cab type is inference: 1955 build + flat overhanging roof/window band in cover photo are consistent with R-6-type 15x15ft cab; not confirmed by nomination text
- Tower material (timber vs steel), stair arrangement/door face, and guy wires (visible in cover photo, omitted) are inferred/omitted
- Manifest height 5.0/6.36m rejected vs documented 30ft tower + cab; total 13.2m includes lightning-rod tip, roof cap 12.55m

## Judge / review summary

_No judge/review summary recorded in index.yaml._
