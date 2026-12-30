---
nrhp_ref: 05001408
nrhp_refs_all:
- 05001408
name: Russell, Charlie and Nancy, Honeymoon Cabin
state: montana
county: Cascade
county_slug: cascade
city: Cascade
address: 20 Russell Dr. S
gers_id: baa51687-9d04-45a8-ab1c-9aaa13f02cd3
status: finished
publishable: true
held_reason: null
lon: -111.698766
lat: 47.2697645
eave_height_m: 5.0
total_height_m: 5.37
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001408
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
  footprint_mismatch: 'MAJOR: Overture/OSM polygon ~9.6x9.5m near-square; cabin is ~9.6m deep (main+lean-to,
    fits) x ~4.4m wide (photo p.3 door+2 windows). Model centred laterally on footprint; true lateral
    offset unknown. Do not fabricate to fit polygon.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/05001408.py
model_file: models/montana/cascade/models-by-gers/baa51687-9d04-45a8-ab1c-9aaa13f02cd3.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.698775
  lat: 47.269775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000072c5c551b9ec5bc0d2730b5d89a247405f402fdcb9ec5bc0444fcaa486a24740d20149d8b7ec5bc05cab3dec85a24740e486df4db7ec5bc0eacf7ea488a2474072c5c551b9ec5bc0d2730b5d89a24740
  bbox:
  - -111.698844
  - 47.269712
  - -111.698688
  - 47.269817
  index_anchor_offset_m: 1.35
---

# 05001408 — Russell, Charlie and Nancy, Honeymoon Cabin

20 Russell Dr. S, Cascade, Cascade County, Montana.

Status **finished**. GERS `baa51687-9d04-45a8-ab1c-9aaa13f02cd3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001408.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- small, rectangular, front-gabled building faces the railroad tracks to the west
- lean-to, shed kitchen addition adorns the rear (east) elevation
- Two metal pipes protrude from the ridge cap
- Stained dark brown, the original board and batten siding
- centered, wood-paneled door flanked by single, original, wood-frame two-over-two double-hung windows
- door, trims, frames, and muntins are painted white

## Footprint mismatch

MAJOR: Overture/OSM polygon ~9.6x9.5m near-square; cabin is ~9.6m deep (main+lean-to, fits) x ~4.4m wide (photo p.3 door+2 windows). Model centred laterally on footprint; true lateral offset unknown. Do not fabricate to fit polygon.

## Gaps

- Footprint width ~2x cabin width; lateral offset of cabin within polygon unknown, centred
- Heights estimated from photo proportion; no NRHP dimension given
- Text contradiction on north fenestration read as south main wall per photo p.5/p.7
- Board-and-batten spacing approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
