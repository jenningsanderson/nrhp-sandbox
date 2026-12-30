---
nrhp_ref: '94001505'
nrhp_refs_all:
- '94001505'
name: Vance Lodge
state: montana
county: Flathead
county_slug: flathead
city: Polebridge
address: Polebridge Loop Rd. N side, about 0.5 mi. NW of Polebridge
gers_id: 003b6772-1e4d-462e-b28c-2ea560dd949b
status: finished
publishable: true
held_reason: null
lon: -114.28984161999999
lat: 48.77862702
eave_height_m: 2.68
total_height_m: 8.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001505
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture polygon is a 7.36x4.72m rectangle rotated ~44deg, far smaller than
    the T-form lodge and not cardinal like the lodge in every photo caption (confidence low; possibly
    an outbuilding or part). ML height 2.68m likewise rejected for a 2-story lodge. Evidence form sculpted
    cardinal, centred on footprint centroid; do not trust footprint fit.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94001505.py
model_file: models/montana/flathead/models-by-gers/003b6772-1e4d-462e-b28c-2ea560dd949b.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.28984161999999
  lat: 48.77862702
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a142bf008c925cc0bbc271cfa9634840887082258d925cc0a27a6b60ab634840346f8be88d925cc020b6f468aa6348404d41c8c38c925cc038fefad7a8634840a142bf008c925cc0bbc271cfa9634840
  bbox:
  - -114.2899114
  - 48.7785902
  - -114.2897951
  - 48.7786675
  index_anchor_offset_m: 0.88
---

# 94001505 — Vance Lodge

Polebridge Loop Rd. N side, about 0.5 mi. NW of Polebridge, Polebridge, Flathead County, Montana.

Status **finished**. GERS `003b6772-1e4d-462e-b28c-2ea560dd949b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001505.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story, rustic cabin, built of square notched logs, chinked now with cement
- The T-form plan involves a two-story, main rectangular mass with a gable roof, with a gabled single story wing
- broad gables, shingled gable ends, exposed rafter tails, and multi-pane windows
- kitchen projecting out to the rear

## Footprint mismatch

MAJOR: Overture polygon is a 7.36x4.72m rectangle rotated ~44deg, far smaller than the T-form lodge and not cardinal like the lodge in every photo caption (confidence low; possibly an outbuilding or part). ML height 2.68m likewise rejected for a 2-story lodge. Evidence form sculpted cardinal, centred on footprint centroid; do not trust footprint fit.

## Gaps

- Footprint/height mismatch major (see footprintMismatch); plan dimensions estimated from photos, no dimensions in S7
- North elevation fenestration inferred; wing interior/kitchen layout not modeled
- Contributing garage, chicken coop, outhouses and shower (Photos pp.3-11) excluded - lodge only
- Log colour from B/W photos, estimated

## Judge / review summary

_No judge/review summary recorded in index.yaml._
