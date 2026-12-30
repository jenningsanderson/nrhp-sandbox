---
nrhp_ref: '92001770'
nrhp_refs_all:
- '92001770'
name: Anderson House
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 1015 W. Watson
gers_id: 0e6eece9-e5dc-48d1-a3a2-aeaef56370d6
status: finished
publishable: true
held_reason: null
lon: -109.43229699999999
lat: 47.0589188
eave_height_m: 4.78
total_height_m: 10.39
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001770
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
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001770.py
model_file: models/montana/fergus/models-by-gers/0e6eece9-e5dc-48d1-a3a2-aeaef56370d6.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.43229699999999
  lat: 47.0589188
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000ea5a7b9faa5b5bc0b47405db888747404a97fe25a95b5bc02a711de38a8747400e315ef3aa5b5bc035b742588d874740aef4da6cac5b5bc0bfba2a508b874740ea5a7b9faa5b5bc0b47405db88874740
  bbox:
  - -109.432399
  - 47.058864
  - -109.432199
  - 47.059001
  index_anchor_offset_m: 1.52
---

# 92001770 — Anderson House

1015 W. Watson, Lewistown, Fergus County, Montana.

Status **finished**. GERS `0e6eece9-e5dc-48d1-a3a2-aeaef56370d6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001770.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, coursed random-sized cut stone residence
- one-story, nearly full-width enclosed porch across the northwest elevation
- porch roof is hipped, supported by four square wooden columns
- narrow-wide-narrow pattern of lights
- diamond pattern muntin
- entry elevation features two symetrically placed windows on the second floor

## Gaps

- Overture height 4.78m below 2-story photo eave; eave 6.3/ridge 9.5 photo-ratio.
- NE/rear fenestration inferred mirror; diamond muntin simplified to diagonal strips; stone tooling/smear mortar not modelled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
