---
nrhp_ref: '86000064'
nrhp_refs_all:
- '86000064'
name: Lewistown Merchantile Company
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 220 E. Main
gers_id: 1e28058a-e01d-42c5-9ef9-fd024f911685
status: finished
publishable: true
held_reason: null
lon: -109.4223046
lat: 47.0683074
eave_height_m: 5.26
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000064
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint 19.6x30.3m rotated rectangle fits photo front:depth ratio; facade placed
    on SE short edge (not NW) because photo p.1 corner geometry puts SW side left, front right, entry
    at south corner — iteration 3 flip. Street-side assignment should be coordinator-checked against Main
    St frontage.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000064.py
model_file: models/montana/fergus/models-by-gers/1e28058a-e01d-42c5-9ef9-fd024f911685.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.4223046
  lat: 47.0683074
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000732cefaa075b5bc06d73637ac28847403c69e1b20a5b5bc051f69672be88474062f54718065b5bc0cc2a6c06b888474099b85510035b5bc0e7a7380ebc884740732cefaa075b5bc06d73637ac2884740
  bbox:
  - -109.422528
  - 47.068116
  - -109.422062
  - 47.068435
  index_anchor_offset_m: 3.6
---

# 86000064 — Lewistown Merchantile Company

220 E. Main, Lewistown, Fergus County, Montana.

Status **finished**. GERS `1e28058a-e01d-42c5-9ef9-fd024f911685`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000064.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- massive two story common bond brick commercial structure with a symmetrically designed facade featuring slightly projecting corner pilasters
- shouldered low slope triangular pediment centered on the street elevation
- formal entry with flanking pilasters and small scale pediment in relief above
- precast accents in diamond pattern in the parapet area
- Second floor windows are grouped in a 2-3-2 fenestration
- First floor display windows are large pane glazing in dark metal frames

## Footprint mismatch

Footprint 19.6x30.3m rotated rectangle fits photo front:depth ratio; facade placed on SE short edge (not NW) because photo p.1 corner geometry puts SW side left, front right, entry at south corner — iteration 3 flip. Street-side assignment should be coordinator-checked against Main St frontage.

## Gaps

- Overture height 5.26m rejected: parapet 8.8/pediment 9.85m by photo proportion (2 tall stories)
- Sign lettering omitted: blank sign panel
- NE side/rear fenestration inferred (not photographed)
- Skintling/corbel detail suggested by capital/head geometry only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
