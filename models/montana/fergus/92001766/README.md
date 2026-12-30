---
nrhp_ref: '92001766'
nrhp_refs_all:
- '92001766'
name: Bright House
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 707 W. Boulevard
gers_id: ebd85d5d-7ac9-43cb-8e86-1f81708a78bf
status: finished
publishable: true
held_reason: null
lon: -109.43265860000001
lat: 47.063768
eave_height_m: 4.5
total_height_m: 8.18
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001766.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001766.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001766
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
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001766.py
model_file: models/montana/fergus/models-by-gers/ebd85d5d-7ac9-43cb-8e86-1f81708a78bf.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.43265860000001
  lat: 47.063768
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000d61f6118b05b5bc02882380f2788474095641d8eae5b5bc06efab31f298847408d25ac8db15b5bc0cb660e492d884740cee0ef17b35b5bc085ee92382b884740d61f6118b05b5bc02882380f27884740
  bbox:
  - -109.432806
  - 47.063692
  - -109.432529
  - 47.063882
  index_anchor_offset_m: 2.21
---

# 92001766 — Bright House

707 W. Boulevard, Lewistown, Fergus County, Montana.

Status **finished**. GERS `ebd85d5d-7ac9-43cb-8e86-1f81708a78bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001766.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2-story, coursed, rock-faced ashlar stone residence
- dramatic gambrel roof
- eaves are flying or flared at the one-story height
- veranda is subdivided into three equal bays by single tapered wood columns
- projecting octagonal bay window with a flat roof
- projecting shed dormer houses a single double-hung window right of center

## Gaps

- FOOTPRINT MISMATCH: Overture/OSM 19.74x9.97m rectangle too long for photographed 3-bay house; main house 15.2x9.2m NW-rooted, SE remainder as documented carport (placement inferred, back half). Coordinator verify/re-match.
- Heights photo proportion: flared eave 3.30m, gambrel break 5.70m, ridge 7.35m, chimney 8.18m; Overture ML 4.50m between eave and break.
- Back dormer/windows and SE end fenestration inferred; text compass for gambrel ends (SW/NE) vs footprint NW/SE ends flagged.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
