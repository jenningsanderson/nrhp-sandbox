---
nrhp_ref: '89001857'
nrhp_refs_all:
- '89001857'
name: Clark, Robert F. and Elizabeth, House
state: oregon
county: Baker
county_slug: baker
city: Baker
address: 1522 Washington Ave.
gers_id: ff748c48-d64f-4a5f-bfeb-3de51680ccbe
status: finished
publishable: true
held_reason: null
lon: -117.82395596923077
lat: 44.777366046153844
eave_height_m: 8.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001857.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001857.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001857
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
source_script: pipeline/manual/89001857.py
model_file: models/oregon/baker/models-by-gers/ff748c48-d64f-4a5f-bfeb-3de51680ccbe.gltf
index: models/oregon/baker/index.yaml
anchor:
  lon: -117.82395596923077
  lat: 44.777366046153844
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000089d349b6ba745dc0468f84228263464029102cfdba745dc09a8ddf25826346408e345df4ba745dc02e7590d783634640b851ae3abc745dc07b6efce483634640522d7d43bc745dc052c77432826346404063cb97bc745dc0a6c5cf35826346400bda3faabc745dc00750429f7e634640db27918ebc745dc072906b9e7e63464035cfb63fbc745dc04282983a7e63464064c91ccbbb745dc04282983a7e634640178b9587bb745dc05a4e9da27e63464089ea52c8ba745dc08ad2399a7e63464089d349b6ba745dc0468f842282634640
  bbox:
  - -117.8240152
  - 44.7772897
  - -117.823896
  - 44.7774626
  index_anchor_offset_m: 1.17
---

# 89001857 — Clark, Robert F. and Elizabeth, House

1522 Washington Ave., Baker, Baker County, Oregon.

Status **finished**. GERS `ff748c48-d64f-4a5f-bfeb-3de51680ccbe`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001857.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Garage/pumphouse excluded
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001857 Robert F. Clark House — REVIEW**

Status: **publishable**

Evidence: Text+photos Italianate bay portico brackets quoins.

Iteration (render1 -> render2, vs photos/text): Render1 brackets toothy; reduced. Render2 south vs photo.

Gaps: Garage excluded.

Script: `pipeline/manual/89001857.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
