---
nrhp_ref: '88001119'
nrhp_refs_all:
- '88001119'
name: Chicago, Milwaukee and St. Paul Passenger Depot
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: River Dr., N
gers_id: 9aba6d45-14a3-4c3a-9722-44220da5f294
status: finished
publishable: true
held_reason: null
lon: -111.30867877272728
lat: 47.50708572727273
eave_height_m: 8.6
total_height_m: 41.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001119
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'Footprint ~61m long vs nomination 250ft (76.2m) x 45ft: polygon is short/truncated
    at baggage end. Form, width and tower rooted to footprint extent; length discrepancy flagged, not
    stretched.'
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/88001119.py
model_file: models/montana/cascade/models-by-gers/9aba6d45-14a3-4c3a-9722-44220da5f294.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.30867877272728
  lat: 47.50708572727273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000039bcea9bfd35bc0419b1c3ee9c0474003e0e9dfbfd35bc01173a48ee9c04740acee4740bbd35bc062a1d634efc04740db6cacc4bcd35bc0b47f5479f1c04740325e4e64c1d35bc0645122d3ebc04740a64ef685c6d35bc09cf28d8de5c04740788b76cbc4d35bc00ffc5ef9e2c0474072a02c21c4d35bc0517b5bfae1c0474090ea854cc3d35bc08c7967fee2c0474096d5cff6c3d35bc04afa6afde3c04740039bcea9bfd35bc0419b1c3ee9c04740
  bbox:
  - -111.3089919
  - 47.5068963
  - -111.3083039
  - 47.5073692
  index_anchor_offset_m: 32.88
---

# 88001119 — Chicago, Milwaukee and St. Paul Passenger Depot

River Dr., N, Great Falls, Cascade County, Montana.

Status **finished**. GERS `9aba6d45-14a3-4c3a-9722-44220da5f294`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001119.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint ~61m long vs nomination 250ft (76.2m) x 45ft: polygon is short/truncated at baggage end. Form, width and tower rooted to footprint extent; length discrepancy flagged, not stretched.

## Gaps

- Trademark tile lettering rendered as plain tile panels (17x10ft at 100ft)
- Blind arcading, corbelled parapet detail and fanlight mullions simplified
- Platform/trackside canopy run and interior waiting-room volume not modelled
- Skylights (ca.1972, west roof slope) omitted as non-historic

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001119 Milwaukee Road Passenger Depot, Great Falls — manual review**

Sources: nomination Text (read, S7/description) + Photos pp.1,3,5,7 (SE/NW/NE/tower) (viewed). Script `pipeline/manual/88001119.py`; renders render1, render2.

Render1: tower cap unrotated, openings buried inside box walls, sign panels invisible. Render2/3 (az0, SE): yawed tile cap, manual arched/upper/baggage panels on box faces, stacked tower shaft so 17x10ft tile sign band at 100ft reads, baggage wing lower. Remaining: sign lettering plain, blind arcading simplified, footprint ~61m vs nomination 76.2m flagged.

Note: shared render() is a painter's-sort preview; occasional triangle interleaving (window trim, sign panels) is a preview artifact, glTF geometry is depth-tested in viewers. Gaps/footprintMismatch/heights recorded in model metadata.json.

### Independent review 2026-12-24 — verdict: fixed/held

Render3 (az0, SE) vs Photos pp.1,7 + text. Largest: pyramidal tower cap vs flat parapet silhouette (p.7); baggage wing tile gable vs flat roof (p.1); blind arches as small dark windows. Fixed flat parapet cap, flat baggage roof+parapet, light blind-arch panels with waiting-room windows, 8 upper windows, arched trio + slit windows below sign, lower main ridge. VERIFIED tower 135ft=41.15m vs total/glTF maxY 41.1m; sign panels 5.2x3.0m=17x10ft centred 30.5m=100ft on 4 sides. footprintMismatch VERIFIED HONEST: model/footprint ~59.5-61m vs nomination 250ft=76.2m x 45ft, width ~13m matches; length flagged not stretched. HELD on truncated baggage length + sign lettering plain.
