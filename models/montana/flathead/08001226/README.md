---
nrhp_ref: 08001226
nrhp_refs_all:
- 08001226
name: Sherwood Lodge
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Grist Rd., Glacier National Park
gers_id: dd0576e4-d9eb-4010-84c0-6d89025254a5
status: finished
publishable: true
held_reason: null
lon: -113.99531196000001
lat: 48.536936780000005
eave_height_m: 5.0
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001226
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
  footprint_mismatch: 'Minor: 10.5x18.65m rectangular Overture polygon used as envelope of two offset
    blocks + east porch; internal block split/offset and porch depth are interpretation of S7+photos,
    not polygon edges.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/08001226.py
model_file: models/montana/flathead/models-by-gers/dd0576e4-d9eb-4010-84c0-6d89025254a5.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.99531196000001
  lat: 48.536936780000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000009294f430b47f5cc08e2e2581bc4448404b896e07b47f5cc0ea2faafbb6444840f893e7b0b17f5cc06de0b31ab7444840409f6ddab17f5cc011df2ea0bc4448409294f430b47f5cc08e2e2581bc444840
  bbox:
  - -113.995373
  - 48.5368342
  - -113.9952204
  - 48.5370064
  index_anchor_offset_m: 2.14
---

# 08001226 — Sherwood Lodge

Grist Rd., Glacier National Park, West Glacier, Flathead County, Montana.

Status **finished**. GERS `dd0576e4-d9eb-4010-84c0-6d89025254a5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001226.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-and-a-half-story log cabin
- two rectangular blocks offset from each other
- each gabled roof covered in heavy cedar shakes
- roof extended over open porch, heavy log posts
- cobblestone kneewall; large cobblestone chimney
- three-sided bay, tall multi-light casements, hipped roof

## Footprint mismatch

Minor: 10.5x18.65m rectangular Overture polygon used as envelope of two offset blocks + east porch; internal block split/offset and porch depth are interpretation of S7+photos, not polygon edges.

## Gaps

- Block split/offset direction inside the rectangular footprint envelope is interpretation; west block offset north inferred from Photo 1 gable layering.
- Carved totem post rendered as plain stacked log post (no carving detail sourced at model scale).
- West/north ground fenestration partly inferred; trees obscure Photos 1-2.
- Boathouse (contributing), garage and septic pumphouse (noncontributing) not modeled - matched footprint is main lodge only.
- Chimney tops ~8.3m exceed 7.0m roof peak; totalHeightM is roof peak.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
