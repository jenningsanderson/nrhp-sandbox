---
nrhp_ref: '88001095'
nrhp_refs_all:
- '88001095'
- '86003691'
name: McCarthy, Margaret, Homestead
state: montana
county: Flathead
county_slug: flathead
city: Big Prairie
address: Glacier National Park
gers_id: 8bf06a1a-ab6f-4276-aaa5-2ddd6e53c663
status: finished
publishable: true
held_reason: null
lon: -114.32349866
lat: 48.80744386
eave_height_m: 5.0
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001095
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
  footprint_mismatch: Merged simplified rectangle 8.0x12.2m (OSM) vs described 17x21ft cabin + E/S additions
    whose dimensions do not sum to it; model sculpted to evidence inside the outline, log block NW, frame
    addition E+S, proportions approximate.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001095.py
model_file: models/montana/flathead/models-by-gers/8bf06a1a-ab6f-4276-aaa5-2ddd6e53c663.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.32349866
  lat: 48.80744386
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/flathead-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000929158f7b4945cc0d1f93aba5b674840d940bad8b4945cc062084a1b586748409e454a0eb3945cc0683b4b35586748405796e82cb3945cc06cec12d55b674840929158f7b4945cc0d1f93aba5b674840
  bbox:
  - -114.3235453
  - 48.8073763
  - -114.3234287
  - 48.80749
  index_anchor_offset_m: 1.46
---

# 88001095 — McCarthy, Margaret, Homestead

Glacier National Park, Big Prairie, Flathead County, Montana.

Status **finished**. GERS `8bf06a1a-ab6f-4276-aaa5-2ddd6e53c663`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001095.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 17- by 21-foot, one-story log house
- lap notch corner timbering, a gable roof with log purlins, and log work in the gable end
- exposed log walls were hand hewn, with quarter pole inserts
- addition wraps around the eastern and southern facades
- kitchen (east) measures approximately 10 by 20 feet, the sun porch (southeast corner) measures 10 by 14 feet, and the bedroom (south) measures 14 by 17 feet
- new front porch with rolled asphalt covering was built in 1951

## Footprint mismatch

Merged simplified rectangle 8.0x12.2m (OSM) vs described 17x21ft cabin + E/S additions whose dimensions do not sum to it; model sculpted to evidence inside the outline, log block NW, frame addition E+S, proportions approximate.

## Gaps

- Front orientation inferred: road west + addition wraps two secondary facades (E+S) => west gable front; photo captions do not state the later view direction
- Described part dimensions do not sum to the 8.0x12.2m footprint; log/addition split inside it is interpretation
- Addition fenestration/siding detail not described; band windows from photo p.7 only
- Colors inferred from B/W photos (weathered log brown, pale frame addition)
- Privy, tool shed, water tower, bathhouse and guest cabins excluded (noncontributing/outside boundary)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
