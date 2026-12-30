---
nrhp_ref: '91000442'
nrhp_refs_all:
- '91000442'
name: Whaley Homestead
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: Wildfowl Rd. W of East Side Hwy., Lee Metcalf Wildlife Refuge
gers_id: 08fec783-bf8c-4f79-af73-7b0901c11188
status: finished
publishable: true
held_reason: null
lon: -114.07722472857142
lat: 46.55150702857143
eave_height_m: 5.45
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000442.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000442.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000442
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: ML footprint is a rotated ~11x15m rectangle with cut SE corner; nominated house
    is near-square cross-axial plan. Model 12.6x12.0m centred, aligned to footprint west edge; ML elongation/cut
    corner not followed.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000442.py
model_file: models/montana/ravalli/models-by-gers/08fec783-bf8c-4f79-af73-7b0901c11188.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.07722472857142
  lat: 46.55150702857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000005b09dd25f1845cc0d014f02197464740734e475bf0845cc030ef16ed964647406da818e7ef845cc0404e98309a4647405a4b5c22f2845cc0e60297c79a464740a8fc10c0f2845cc048799c5896464740a214634ff1845cc06c6924f8954647405b09dd25f1845cc0d014f02197464740
  bbox:
  - -114.0773163
  - 46.5514517
  - -114.0771425
  - 46.5515985
  index_anchor_offset_m: 2.96
---

# 91000442 — Whaley Homestead

Wildfowl Rd. W of East Side Hwy., Lee Metcalf Wildlife Refuge, Stevensville, Ravalli County, Montana.

Status **finished**. GERS `08fec783-bf8c-4f79-af73-7b0901c11188`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000442.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, log building covered with pine (and later some larch) weatherboard siding
- cross-axial plan of the house is symmetrical with four, steeply pitched gables
- four single-story ells—two are porches, two are projecting rooms
- verge boards with a repeating hand-carved clover motif
- tall, narrow, pedimented, 4-over-4, double-hung sash windows
- small, off-center pantry window with four fixed panes

## Footprint mismatch

ML footprint is a rotated ~11x15m rectangle with cut SE corner; nominated house is near-square cross-axial plan. Model 12.6x12.0m centred, aligned to footprint west edge; ML elongation/cut corner not followed.

## Gaps

- ML footprint shape mismatch (see footprintMismatch)
- Main house only: cooler/oil house, bunkhouse, outhouse and foundations are separate resources outside matched footprint, not modeled
- Gable peak 8.7m by photo steepness; manifest total 7.63m judged too low
- Clover vergeboard motif represented by trim strips only, not carved detail
- Porch column spool ornament / chamfered originals not modeled (square stanchions per present state)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
