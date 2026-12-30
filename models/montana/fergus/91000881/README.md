---
nrhp_ref: '91000881'
nrhp_refs_all:
- '91000881'
name: N-Bar Ranch
state: montana
county: Fergus
county_slug: fergus
city: Grass Range
address: 15 mi. SW of Grass Range
gers_id: 804780eb-bca1-449c-901a-ae9c043e9e28
status: finished
publishable: true
held_reason: null
lon: -108.93901488000002
lat: 46.85414858
eave_height_m: 4.26
total_height_m: 6.81
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000881.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000881.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000881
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
  footprint_mismatch: 'District/complex: NRHP polygon contains 16 buildings; matched footprint is one
    13.2x11.8m ML rectangle near complex center, identity uncertain (medium confidence). Modeled only
    that building as documented T-shaped cookhouse/office form; main residence, barns, quonset and all
    other contributing buildings are outside this footprint and not modeled. ML rectangle likely merges
    wings/porches into boun…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000881.py
model_file: models/montana/fergus/models-by-gers/804780eb-bca1-449c-901a-ae9c043e9e28.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -108.93901488000002
  lat: 46.85414858
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000d0285dfa173c5bc04599b278566d4740a52a12b81a3c5bc02e156580556d4740dbfb54151a3c5bc041029024526d47403c9a3457173c5bc0ed45b41d536d4740d0285dfa173c5bc04599b278566d4740
  bbox:
  - -108.9391308
  - 46.8540693
  - -108.9389246
  - 46.8542014
  index_anchor_offset_m: 1.75
---

# 91000881 — N-Bar Ranch

15 mi. SW of Grass Range, Grass Range, Fergus County, Montana.

Status **finished**. GERS `804780eb-bca1-449c-901a-ae9c043e9e28`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000881.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Thirteen structures at the N-Bar Ranch headquarters contribute
- cookhouse is a single story, T-shaped building with a moderately-pitched gabled roof
- Shed roofs project to cover porch entrances in the northeast and southeast corners; a long porch spans the south side
- many of the major ranch buildings are finished with white paint and green roofing
- exterior is sided with milled clapboards and is simply trimmed with cornerboards
- corbelled brick chimney rises near the intersection of the wood shingle roofs

## Footprint mismatch

District/complex: NRHP polygon contains 16 buildings; matched footprint is one 13.2x11.8m ML rectangle near complex center, identity uncertain (medium confidence). Modeled only that building as documented T-shaped cookhouse/office form; main residence, barns, quonset and all other contributing buildings are outside this footprint and not modeled. ML rectangle likely merges wings/porches into bounding box.

## Gaps

- IDENTITY UNCERTAIN: matched building not named in match data; T-form cookhouse/office type inferred from central position, 13.2x11.8m ML rectangle, height
- Other 15 buildings (13 contributing total) not modeled
- Enclosed NE porch omitted in iteration 2 (blocked open porch); shed porches retained
- Render wall reads grey due texture averaging; glTF wall is near-white clapboard

## Judge / review summary

_No judge/review summary recorded in index.yaml._
