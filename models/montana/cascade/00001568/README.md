---
nrhp_ref: 00001568
nrhp_refs_all:
- 00001568
name: Masonic Temple
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 821 Central Ave.
gers_id: 5b654b05-ead9-4196-8f2e-3723d667237c
status: finished
publishable: true
held_reason: null
lon: -111.29248363846153
lat: 47.50564721538462
eave_height_m: 9.3
total_height_m: 17.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001568
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: 'Minor: Overture footprint used as-is incl. south entry-tower protrusion (x-5.6..3.9,
    slightly west of centre vs symmetrical photo) and north appendage strip; corner gabled bays project
    0.55m beyond footprint south edge per photo.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00001568.py
model_file: models/montana/cascade/models-by-gers/5b654b05-ead9-4196-8f2e-3723d667237c.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.29248363846153
  lat: 47.50564721538462
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d00000071d9322abad25bc0d53c47e4bbc047406be8b00cbbd25bc052ba4fe9bbc047400be0771dbbd25bc00e0cc5c2b5c04740a7093609b9d25bc07f51ddb7b5c0474024873e0eb9d25bc074f112f7b3c04740912c6002b7d25bc07af601edb3c0474013af57fdb6d25bc01411b4b8b5c04740f13d6d9eb4d25bc05cd71eacb5c0474086e63a8db4d25bc0b2c288d8bbc0474085faa765b5d25bc09a80badcbbc04740087d9f60b5d25bc046d84baebdc04740f45b2a25bad25bc0228c9fc6bdc0474071d9322abad25bc0d53c47e4bbc04740
  bbox:
  - -111.2926706
  - 47.5054909
  - -111.29227
  - 47.5057915
  index_anchor_offset_m: 1.3
---

# 00001568 — Masonic Temple

821 Central Ave., Great Falls, Cascade County, Montana.

Status **finished**. GERS `5b654b05-ead9-4196-8f2e-3723d667237c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001568.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Standing three stories in height, it is a massive, brown brick building, basically symmetrical in its design
- gabled towers tying into a continuous flat parapet of contrasting blond brick
- parapet is trimmed with checkerboard polychrome brickwork beneath a dark row of brick coping
- massive full height, gabled entry tower dominates the design and divides this elevation into two equal halves
- flanking entrances set under round, brick arches with sandstone keystones
- Stepped, polychrome brickwork trims the top gable, and frames a central terra cotta medallion bearing the diamond-shaped Masonic emblem

## Footprint mismatch

Minor: Overture footprint used as-is incl. south entry-tower protrusion (x-5.6..3.9, slightly west of centre vs symmetrical photo) and north appendage strip; corner gabled bays project 0.55m beyond footprint south edge per photo.

## Gaps

- Height: Overture eave 9.3m/total 15.08m rejected as too low for 18ft lodge ceilings (S7); parapet 14.2m/corner gables ~15.95m/tower 17.3m by photo proportion, not surveyed.
- Checkerboard/polychrome patterning approximated with alternating blocks; terra-cotta squares/medallion simplified.
- Infilled east/west/north openings shown as trim/arch panels, not brick infill texture.
- Fire escape simplified to platforms/stair flight on north wall.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
