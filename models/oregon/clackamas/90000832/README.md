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
lon: -122.71809751370128
lat: 45.40439868468999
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
