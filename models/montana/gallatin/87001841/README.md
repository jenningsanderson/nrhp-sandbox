---
nrhp_ref: '87001841'
nrhp_refs_all:
- '87001841'
name: St. James Episcopal Church and Rectory
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 9 W. Olive
gers_id: fb40bf3a-8638-4e0b-8042-7ff16b1a601e
status: finished
publishable: true
held_reason: null
lon: -111.03750170909092
lat: 45.67751089090909
eave_height_m: 3.99
total_height_m: 24.38
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001841.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001841.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001841
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Merged: OSM polygon 42.6 x 33.1 m merges church, rectory, 1940 chapel and a north
    connector band (later parish hall / garage-apartment). Only the two contributing buildings + described
    chapel modeled; north band centre/west left empty. ML height 3.99 m rejected vs text 40 ft gables
    / 80 ft cross.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001841.py
model_file: models/montana/gallatin/models-by-gers/fb40bf3a-8638-4e0b-8042-7ff16b1a601e.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03750170909092
  lat: 45.67751089090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 0103000000010000000b0000008b2b781b65c25bc07a522635b4d64640ce99a37d62c25bc01517ec2bb4d64640ebe0606f62c25bc0ed5003bcbbd64640b5650ae764c25bc0538c3dc5bbd64640970744e364c25bc028bfa0e0bdd64640820ea9586bc25bc06fb31df8bdd646408e4699686bc25bc0c78d113fb5d646403b3a090069c25bc0f711ae36b5d64640413ff8f568c25bc00c282f8dbad6464067b1b90f65c25bc02a6fec7ebad646408b2b781b65c25bc07a522635b4d64640
  bbox:
  - -111.0378057
  - 45.6773734
  - -111.037258
  - 45.6776724
  index_anchor_offset_m: 12.9
---

# 87001841 — St. James Episcopal Church and Rectory

9 W. Olive, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `fb40bf3a-8638-4e0b-8042-7ff16b1a601e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001841.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The St. James Episcopal Church has a cruciform plan with a bell tower at the southeast corner and an arched entrance at the base of the tower
- Windows are fixed stained glass, with plexiglass storms, set in Gothic arched openings along the east and west elevations and in a rose window in the center of the gable end of the main (south) facade
- Stone butresses are set between each set of windows on the east and west elevations
- The bearing wall construction is finished in cut sandstone and rests on a cut stone foundation
- the steeply pitched gable roof is covered with grey asphalt shingles. Black shingles were used on the witch's cap bell tower roof
- It is 80 feet long by 30 feet wide, with a copper cross whose top is 80 feet from the sidewalk. Each of the main gables, which are 40 feet high

## Footprint mismatch

Merged: OSM polygon 42.6 x 33.1 m merges church, rectory, 1940 chapel and a north connector band (later parish hall / garage-apartment). Only the two contributing buildings + described chapel modeled; north band centre/west left empty. ML height 3.99 m rejected vs text 40 ft gables / 80 ft cross.

## Gaps

- North connector band of merged footprint (later parish hall / rectory garage-apartment) left empty - non-contributing per nomination, flagged
- Nave eave 6.4 m and tower stage heights by photo proportion; gable 12.19 m and cross 24.38 m from text
- Stained glass modeled dark; opalescent/cathedral glass color not replicated
- Rectory rear/east fenestration partly inferred; trees obscure bay in photo p.3

## Judge / review summary

_No judge/review summary recorded in index.yaml._
