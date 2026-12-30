---
nrhp_ref: '90000832'
nrhp_refs_all:
- '90000832'
name: Bates, John M. and Elizabeth, House No. 4
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 4101 South Shore Blvd.
gers_id: 45e2adea-1920-40f9-938b-aac72e6f3c52
status: finished
publishable: true
held_reason: null
lon: -122.71807687941178
lat: 45.40443292941176
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000832
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: '{''footprintAreaM2'': 705, ''note'': ''south lobe ~19x20m modelled; north lobe
    ~14x15m at a different angle joined by neck, not modelled''}'
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000832.py
model_file: models/oregon/clackamas/models-by-gers/45e2adea-1920-40f9-938b-aac72e6f3c52.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.71807687941178
  lat: 45.40443292941176
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000022000000a0bd9fbff5ad5ec049b1edfec2b3464035c291f6f5ad5ec0dd8431d8c3b34640c3bb5cc4f7ad5ec0907758f2c2b346409a2bde23f6ad5ec0f96e4e80bcb34640775b3343f4ad5ec0abb7616fbdb346407da53d6ff4ad5ec06fe12f1cbeb346403689e6a6f2ad5ec0feaf84ffbeb346403c180c09f3ad5ec056ad9685c0b34640dd126f53f2ad5ec08bc058dfc0b346401f752acff2ad5ec03d4bebcac2b346402a7c6c81f3ad5ec031b7d672c2b346401eceb2ddf3ad5ec01941bedfc3b3464006baf605f4ad5ec0ba0a73ccc3b34640ad29da66f4ad5ec000cba54cc5b34640f4ef445af4ad5ec01897aab4c5b34640a150aad8f3ad5ec00027ca94c5b34640b3316596f3ad5ec0419a56afc7b346408f13cbd2f3ad5ec0b81270bec7b346401e8997a7f3ad5ec09364671bc9b3464006e56cf0f4ad5ec03abd416ac9b346406b20a7f9f4ad5ec028243e1cc9b3464011ecaea2f5ad5ec0a5cf5845c9b346408e52ae95f5ad5ec0109ab8b0c9b34640e178e349f7ad5ec051e56a1acab34640bdb66dcef7ad5ec0a77fa4e3c5b3464094f8dc09f6ad5ec07d76c075c5b34640ca8168f7f5ad5ec0faab110bc6b346401d52b1d6f5ad5ec02a30ae02c6b34640d6a24ff5f5ad5ec012ac600ac5b34640f9331713f6ad5ec030f31dfcc4b3464053f245d6f5ad5ec0542b5d0bc4b346408864c8b1f5ad5ec01fa2d11dc4b34640ee43de72f5ad5ec0725ead24c3b34640a0bd9fbff5ad5ec049b1edfec2b34640
  bbox:
  - -122.7182499
  - 45.4041901
  - -122.7179154
  - 45.4046052
  index_anchor_offset_m: 4.11
---

# 90000832 — Bates, John M. and Elizabeth, House No. 4

4101 South Shore Blvd., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `45e2adea-1920-40f9-938b-aac72e6f3c52`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000832.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'footprintAreaM2': 705, 'note': 'south lobe ~19x20m modelled; north lobe ~14x15m at a different angle joined by neck, not modelled'}

## Gaps

- North lobe not modelled; courtyard interior not modelled
- Shared polygon split needed

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000832 Bates House No. 4 — REVIEW**

Status: **held**

Evidence: 1954 Pipes square main volume around courtyard, white stucco, dark board gables, cedar roof, east 2-story bay, porch hood on iron rods, daylight basement.

Iteration (render1 -> render2, vs photos/text): Render1 roof too low/sprawling and courtyard slab spiked through hip; raised ridge, recessed court. Render2 matches low white house + east bay in lake photo.

Gaps: HELD footprint two angled lobes 705m2; south lobe only modelled.

Script: `pipeline/manual/90000832.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **held**.
