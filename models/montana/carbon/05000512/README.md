---
nrhp_ref: '05000512'
nrhp_refs_all:
- '05000512'
name: Gebo Barn
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 2.5 mi. S. of Fromberg on River Rd.
gers_id: 508c210f-8a96-4685-ae11-2bf0b60abbed
status: finished
publishable: true
held_reason: null
lon: -108.90605218181818
lat: 45.354158454545455
eave_height_m: 6.5
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000512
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
  footprint_mismatch: ML footprint 48.8m long with asymmetric side bays (north bay shifted west, south
    bay east) vs text symmetric cross-plan 154x72ft (46.9x21.9m); sculpted symmetric evidence form on
    footprint 12deg axis/centroid, so model does not exactly fill ML polygon.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/05000512.py
model_file: models/montana/carbon/models-by-gers/508c210f-8a96-4685-ae11-2bf0b60abbed.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.90605218181818
  lat: 45.354158454545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b0000001f679ab0fd395bc08a1c226e4ead4640925cfe43fa395bc0c51a2e724fad46404a7cee04fb395bc04c1aa37554ad4640f1643733fa395bc0fe7c5bb054ad4640f14a92e7fa395bc061a6ed5f59ad4640deab5626fc395bc09dd843fb58ad46400e164ed2fc395bc01e1b81785dad464024d6e253003a5bc012a1116c5cad4640548ec9e2fe395bc00b5f5feb52ad46401f4df564fe395bc01dca501553ad46401f679ab0fd395bc08a1c226e4ead4640
  bbox:
  - -108.90627
  - 45.353956
  - -108.905896
  - 45.354415
  index_anchor_offset_m: 6.09
---

# 05000512 — Gebo Barn

2.5 mi. S. of Fromberg on River Rd., Fromberg, Carbon County, Montana.

Status **finished**. GERS `508c210f-8a96-4685-ae11-2bf0b60abbed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000512.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-and-one-half story, cross-plan barn
- 154-feet long and 72-feet at its widest across the center bay
- concrete walls are approximately 20-feet high
- walls of the gambrel ends are clad with wood drop siding, which is painted barn red
- roof is clad with white jointed metal roofing material
- large central ventilator or cupola mimicking the plan and roof type of the barn

## Footprint mismatch

ML footprint 48.8m long with asymmetric side bays (north bay shifted west, south bay east) vs text symmetric cross-plan 154x72ft (46.9x21.9m); sculpted symmetric evidence form on footprint 12deg axis/centroid, so model does not exactly fill ML polygon.

## Gaps

- Ridge/cupola heights by photo proportion (no text height); weathervane animals simplified to silhouette boxes
- Cross-gambrel valley intersections are overlapping roof planes, not cut valleys
- Interior/truss system not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
