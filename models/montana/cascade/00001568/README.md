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
lon: -111.2924703
lat: 47.5056398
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
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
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
