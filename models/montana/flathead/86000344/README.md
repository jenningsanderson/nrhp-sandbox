---
nrhp_ref: '86000344'
nrhp_refs_all:
- '86000344'
name: Gunsight Pass Shelter
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Jct. of Gunsight Pass Trail and the Continental Divide
gers_id: db2bab72-d4af-4cac-ba74-aca4782c3d2d
status: finished
publishable: true
held_reason: null
lon: -113.73850262
lat: 48.609321220000005
eave_height_m: 3.0
total_height_m: 4.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000344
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
  footprint_mismatch: Footprint rectangle 5.72x4.15m (NW-SE long axis) is longer than the 14x16ft drawing
    specification (4.27x4.88m); kept because photo length/width ratio matches footprint, discrepancy flagged.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000344.py
model_file: models/montana/flathead/models-by-gers/db2bab72-d4af-4cac-ba74-aca4782c3d2d.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.73850262
  lat: 48.609321220000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000905db3a6436f5cc078369a12ff4d48406ce05861446f5cc02b57d350fe4d48404f852e97436f5cc01f813ffcfc4d4840730289dc426f5cc06c6006befd4d4840905db3a6436f5cc078369a12ff4d4840
  bbox:
  - -113.7385486
  - 48.609283
  - -113.7384559
  - 48.6093467
  index_anchor_offset_m: 0.7
---

# 86000344 — Gunsight Pass Shelter

Jct. of Gunsight Pass Trail and the Continental Divide, West Glacier, Flathead County, Montana.

Status **finished**. GERS `db2bab72-d4af-4cac-ba74-aca4782c3d2d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000344.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, gable-roofed talus rock cabin with five log purlins extended beyond the eave
- combination of corrugated metal and boards covers the roof
- walls, of locally quarried, undressed stone, are randomly coursed with cement chinking and stone spalls
- entryway centered in the south wall and small window openings to the east and west
- low chimney extends through the north gable end
- specified at 14xl6-ft. building with rock walls

## Footprint mismatch

Footprint rectangle 5.72x4.15m (NW-SE long axis) is longer than the 14x16ft drawing specification (4.27x4.88m); kept because photo length/width ratio matches footprint, discrepancy flagged.

## Gaps

- Footprint 5.72x4.15m kept vs drawing 14x16ft (4.27x4.88m); photo ratio supports footprint
- Manifest area-default heights 3.0/5.8 rejected; heights by photo proportion
- Board-covered roof section location not distinguishable in photos; corrugated throughout with ribs
- Interior stone firepit not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
