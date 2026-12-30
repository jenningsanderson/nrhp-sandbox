---
nrhp_ref: '86000340'
nrhp_refs_all:
- '86000340'
name: Bowman Lake Patrol Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Lower end of Bowman Lake 1/2 mi. E of Bowman Lake Ranger Station
gers_id: 047b89eb-a3e0-4111-8624-8c9366c8964b
status: finished
publishable: true
held_reason: null
lon: -114.1928576
lat: 48.8276706
eave_height_m: 5.0
total_height_m: 4.83
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000340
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
  footprint_mismatch: 'MAJOR: Overture/OSM footprint rectangle 13.0x10.8m is roughly 1.5x the cabin in
    each dimension (photo door/post proportions give ~5.2m width, ~8.8m including porch). Evidence-sized
    cabin is centred in the footprint along its E-W long axis; footprint should be re-traced smaller.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000340.py
model_file: models/montana/flathead/models-by-gers/047b89eb-a3e0-4111-8624-8c9366c8964b.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.192876
  lat: 48.82767988
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000001ab27048598c5cc05aec9ba0f2694840147f6f2e598c5cc08044b86eef6948402d12c946568c5cc0fcefd297ef6948403345ca60568c5cc06c578dcaf26948401ab27048598c5cc05aec9ba0f2694840
  bbox:
  - -114.1929494
  - 48.8276194
  - -114.1927659
  - 48.8277219
  index_anchor_offset_m: 1.69
---

# 86000340 — Bowman Lake Patrol Cabin

Lower end of Bowman Lake 1/2 mi. E of Bowman Lake Ranger Station, West Glacier, Flathead County, Montana.

Status **finished**. GERS `047b89eb-a3e0-4111-8624-8c9366c8964b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000340.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- typical log snowshoe cabin with a gable roof extension that creates a front porch area
- logs are reverse saddle-notched with full sapling chinking
- Nine log purlins are supporting the sheet metal gable roof with vertical log supports and collar beam in the gable end of the extended porch
- structure rests on a rock foundation
- pair of six-light windows along the north wall
- small multi-light windows were a significant design element

## Footprint mismatch

MAJOR: Overture/OSM footprint rectangle 13.0x10.8m is roughly 1.5x the cabin in each dimension (photo door/post proportions give ~5.2m width, ~8.8m including porch). Evidence-sized cabin is centred in the footprint along its E-W long axis; footprint should be re-traced smaller.

## Gaps

- Footprint 13.0x10.8m far oversized for a patrol cabin; evidence-sized cabin centred in it
- Porch-end orientation inferred (E gable end, along footprint long axis); no direction caption in Photos PDF
- Picnic table under porch and interior stove/cupboard (pp.3,5) not modeled; antlers simplified
- Manifest area-default heights 5.0/7.13 rejected; eave 2.7/ridge 4.83 by photo proportion

## Judge / review summary

_No judge/review summary recorded in index.yaml._
