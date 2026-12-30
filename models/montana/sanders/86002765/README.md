---
nrhp_ref: '86002765'
nrhp_refs_all:
- '86002765'
name: Tourist Hotel
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 101 Main St.
gers_id: 81979e2a-8a9d-488d-b62b-bec588fa9668
status: finished
publishable: true
held_reason: null
lon: -115.34610186
lat: 47.59394626
eave_height_m: 7.0
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002765.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002765.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002765
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002765.py
model_file: models/montana/sanders/models-by-gers/81979e2a-8a9d-488d-b62b-bec588fa9668.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.34610186
  lat: 47.59394626
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 0103000000010000000500000092bfc5d427d65cc09399c1ce03cc4740cf25660726d65cc0b72d252603cc4740357ee19524d65cc084d3275e0acc4740f817416326d65cc0cb7fed050bcc474092bfc5d427d65cc09399c1ce03cc4740
  bbox:
  - -115.3461811
  - 47.5938461
  - -115.345983
  - 47.5940864
  index_anchor_offset_m: 46.31
---

# 86002765 — Tourist Hotel

101 Main St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `81979e2a-8a9d-488d-b62b-bec588fa9668`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002765.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Main/addition split inferred; footprint wider than 27ft main block
- HOTEL sign blank slab, no lettering
- Colours from B/W photo + text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002765 Tourist Hotel — REVIEW (Tier C batch C 2026-12-28)**

Match: matched GERS 81979e2a-8a9d-488d-b62b-bec588fa9668 assumptive=True tier C distanceM 30.47
Evidence: Nearest 81979e2a (30.5m, 217.8m2, 16.1x26.8m) accepted assumptive: 801 Main Street West at its N edge = 101 Main renumbered; footprint = 27x62ft main + kitchen/cinder additions merged (width/depth exceed main block alone, labeled); c24b2b82 W rejected: Gem Saloon 808 Main, already claimed in Sanders index, contains 807 Main Street West; e0e9ba09 E rejected: 508m2 merged block named Genki Asian Cafe, 709 Main Street West

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002765.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002765.pdf (cache conflation/montana-tierc-batchc/cache/86002765-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3.5} mean 3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- Main/addition split inferred; footprint wider than 27ft main block
- HOTEL sign blank slab, no lettering
- Colours from B/W photo + text

Result: finished models/montana/sanders/models-by-gers/81979e2a-8a9d-488d-b62b-bec588fa9668.gltf bytes=67812 sha256=f719c69cc377abfa01887bc155f66a1edf3abbe164ea50ceedf67509942b50a6
