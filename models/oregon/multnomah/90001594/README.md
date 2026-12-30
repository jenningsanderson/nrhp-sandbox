---
nrhp_ref: '90001594'
nrhp_refs_all:
- '90001594'
name: Buck Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 415 NW. Twenty-first Ave.
gers_id: 4c0575e4-f4c0-4039-972d-9e8270976007
status: finished
publishable: true
held_reason: null
lon: -122.69463455333333
lat: 45.525888306666666
eave_height_m: 15.6
total_height_m: 16.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001594
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/90001594.py
model_file: models/oregon/multnomah/models-by-gers/4c0575e4-f4c0-4039-972d-9e8270976007.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69463455333333
  lat: 45.525888306666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000dde1c0f572ac5ec08b92eb014ec34640e3fdb8fd72ac5ec00d0fab894fc346406c9ca80073ac5ec04883802150c346409b374e0a73ac5ec01e5abff451c34640ddf52dce73ac5ec04dde5bec51c3464071b504cf73ac5ec035ca9f1452c3464047d4fa1175ac5ec0e8d0330752c346403bb077da75ac5ec0ac14a7ff51c34640642f25dc75ac5ec0f464485f52c34640d5850e7077ac5ec0536d814e52c34640c94d1e6077ac5ec04f74023f4fc346402e2d342177ac5ec00db386414fc34640bdd0121a77ac5ec07927fad74dc3464053ded8fd74ac5ec002ddf2ec4dc34640dde1c0f572ac5ec08b92eb014ec34640
  bbox:
  - -122.6947899
  - 45.5258131
  - -122.6945166
  - 45.5259513
  index_anchor_offset_m: 2.14
---

# 90001594 — Buck Apartment Building

415 NW. Twenty-first Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `4c0575e4-f4c0-4039-972d-9e8270976007`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001594.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Octagonal bays faceted as boxes; rear sleeping porches not detailed
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001594 Buck Apartment Building — REVIEW**

Status: **publishable**

Evidence: Text+photos 5st plaster/brown/cream brick, arches, octagonal bays, balconies, cornice.

Iteration (render1 -> render2, vs photos/text): Render1 roof parapet open; added slab roof. Render2 west facade vs photo.

Gaps: Bays faceted.

Script: `pipeline/manual/90001594.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
