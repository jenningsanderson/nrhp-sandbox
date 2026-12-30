---
nrhp_ref: '14000078'
nrhp_refs_all:
- '14000078'
name: Yodeler Motel
state: montana
county: Carbon
county_slug: carbon
city: Red Lodge
address: 601 S. Broadway Ave.
gers_id: 855397d7-107d-4c4d-8706-c0af1ae82f23
status: finished
publishable: true
held_reason: null
lon: -109.247772
lat: 45.1825215
eave_height_m: 5.0
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000078
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint 8.16x6.08m cannot contain a 14-main-room + 10-basement-room
    motel — fragment or wrong match. Evidence form (~44m long x 9m wide from 7 paired-entry bays, office/drive-through
    at north end) modeled centered on footprint; length is an estimate, flagged.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/14000078.py
model_file: models/montana/carbon/models-by-gers/855397d7-107d-4c4d-8706-c0af1ae82f23.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -109.2477824
  lat: 45.182516
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000007dca3159dc4f5bc0addba0f65b9746402ba4fca4da4f5bc0addba0f65b9746402ba4fca4da4f5bc0717500c45d9746407dca3159dc4f5bc0717500c45d9746407dca3159dc4f5bc0addba0f65b974640
  bbox:
  - -109.247824
  - 45.182494
  - -109.24772
  - 45.182549
  index_anchor_offset_m: 1.02
---

# 14000078 — Yodeler Motel

601 S. Broadway Ave., Red Lodge, Carbon County, Montana.

Status **finished**. GERS `855397d7-107d-4c4d-8706-c0af1ae82f23`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000078.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, No-Style commercial building
- Chalet-style gable-front on the north end
- guest rooms extend in a wing to the south
- painted white brick walls
- saltbox roof sheathed in corrugated metal
- Parapets occur on the north and south elevations

## Footprint mismatch

MAJOR: Overture footprint 8.16x6.08m cannot contain a 14-main-room + 10-basement-room motel — fragment or wrong match. Evidence form (~44m long x 9m wide from 7 paired-entry bays, office/drive-through at north end) modeled centered on footprint; length is an estimate, flagged.

## Gaps

- TEXT-ONLY: Photos PDF is NPS not-digitized placeholder; render-vs-text review only
- Overall length/width/heights estimated from room/bay counts — no dimensions in nomination
- Sign lettering not modeled (blank sign panels); scrolled barge/baluster detail simplified
- Saltbox slope orientation (long slope east) inferred from porch eaves, not stated

## Judge / review summary

_No judge/review summary recorded in index.yaml._
