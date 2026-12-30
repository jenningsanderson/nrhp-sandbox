---
nrhp_ref: '92001765'
nrhp_refs_all:
- '92001765'
name: Lewis House
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 702 W. Boulevard
gers_id: f12fe584-bee9-4fab-91e4-725082054027
status: finished
publishable: true
held_reason: null
lon: -109.43306128571429
lat: 47.06432385714286
eave_height_m: 5.41
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001765.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001765.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001765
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
  footprint_mismatch: 'Moderate: OSM footprint is an L (12.1m front x 22.9m deep) merging main cube +
    veranda return + rear one-story projection + garage; split points (veranda v-11..-9.2, cube to v1.9,
    projection to v7.2, garage to v11.89) are interpretation of text/photos, not footprint breaks. Front
    faces SE in footprint axes despite caption cardinal labels.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001765.py
model_file: models/montana/fergus/models-by-gers/f12fe584-bee9-4fab-91e4-725082054027.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.43306128571429
  lat: 47.06432385714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000007461a417b55b5bc0ca4faa7d3a88474019e25817b75b5bc0b77c24253d884740847ea65eb75b5bc0c32adec83c884740c539eae8b85b5bc00aa359d93e884740eeb25f77ba5b5bc0823b50a73c8847401fb935e9b65b5bc04f965aef378847407461a417b55b5bc0ca4faa7d3a884740
  bbox:
  - -109.433256
  - 47.064207
  - -109.432928
  - 47.064418
  index_anchor_offset_m: 2.42
---

# 92001765 — Lewis House

702 W. Boulevard, Lewistown, Fergus County, Montana.

Status **finished**. GERS `f12fe584-bee9-4fab-91e4-725082054027`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001765.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- central mass of this two-story Prairie style residence is a cube in form, with the exception of a re-entrant corner at the right front corner
- walls are of uncoursed cut stone construction
- veranda extends across the front or entry elevation of the house and returns along the northeast elevation
- roof is essentially pyramidal, covered with composition shingles, and has a hipped dormer centered on the front of the house
- massive wood columns that support the veranda and define the bays. They are square, tapered, and grouped in pairs
- Two stone chimneys extend through the roof plane along the east side of the house

## Footprint mismatch

Moderate: OSM footprint is an L (12.1m front x 22.9m deep) merging main cube + veranda return + rear one-story projection + garage; split points (veranda v-11..-9.2, cube to v1.9, projection to v7.2, garage to v11.89) are interpretation of text/photos, not footprint breaks. Front faces SE in footprint axes despite caption cardinal labels.

## Gaps

- Rear projection/garage split within merged footprint is interpretation; garage width likely overstated
- Sunroom above return veranda simplified
- Stone color estimated from B/W photos
- ML eave 5.41m raised to 6.4m for two tall stone stories; manifest total 9.9m kept

## Judge / review summary

_No judge/review summary recorded in index.yaml._
