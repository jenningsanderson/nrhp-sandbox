---
nrhp_ref: '97000254'
nrhp_refs_all:
- '97000254'
name: Geraldine Milwaukee Depot
state: montana
county: Chouteau
county_slug: chouteau
city: Geraldine
address: Railroad Ave., approximately 10 mi S of MT 80
gers_id: 5b3eda89-ebb6-4920-bc37-9deab419f251
status: finished
publishable: true
held_reason: null
lon: -110.26560976923078
lat: 47.60385480769231
eave_height_m: 5.0
total_height_m: 5.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000254
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97000254.py
model_file: models/montana/chouteau/models-by-gers/5b3eda89-ebb6-4920-bc37-9deab419f251.gltf
index: models/montana/chouteau/index.yaml
anchor:
  lon: -110.26560976923078
  lat: 47.60385480769231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000d0000001e30b4dfff905bc0cf37fd3449cd474012fb5f09ff905bc0233c90ab47cd47407e13af57fd905bc03aa6385849cd47401ff1d01cfe905bc063f19bc24acd4740729307d8fd905bc07a8f8e064bcd4740ef3b86c7fe905bc0b573f5be4ccd474036751e15ff905bc0389ac8714ccd4740f3aace6a01915bc06cb587bd50cd47402285573703915bc0ba5807f64ecd4740d0a6d9f200915bc09ead28ca4acd4740dcf5d21401915bc0c8fec3a74acd47402aadbf2500915bc08d1a5def48cd47401e30b4dfff905bc0cf37fd3449cd4740
  bbox:
  - -110.2658213
  - 47.6037497
  - -110.2654628
  - 47.6040265
  index_anchor_offset_m: 2.13
---

# 97000254 — Geraldine Milwaukee Depot

Railroad Ave., approximately 10 mi S of MT 80, Geraldine, Chouteau County, Montana.

Status **finished**. GERS `5b3eda89-ebb6-4920-bc37-9deab419f251`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000254.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint fits text dims (29.3m long, 9.6m across bays vs 24ft main + projections); no mismatch beyond eaves/bays.
- Eave 3.55m/ridge 5.65m by photo end-width ratio; Overture height null, manifest area-default total 9.8m rejected. Chimneys to ~6.9m.
- GERALDINE lettering not modeled (blank sign panels both ends); west-end sign per text though p.3 shows none.
- Bank counts beyond text sentence follow photos pp.5/7 (extra centre banks); exact door/bank positions along 96ft are photo-proportioned inference.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
