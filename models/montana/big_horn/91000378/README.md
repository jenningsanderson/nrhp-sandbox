---
nrhp_ref: '91000378'
nrhp_refs_all:
- '91000378'
name: Reno Apartments
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 719 N. Custer Ave.
gers_id: bded8cdd-af32-4da5-a4f9-5cd40a8a5404
status: finished
publishable: true
held_reason: null
lon: -107.6071886
lat: 45.7360193
eave_height_m: 5.3
total_height_m: 10.57
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000378
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Moderate-major: Overture ML polygon is L-shaped 23.9x13.8m, merging the 18.8x13.4m
    apartment block with a 5.0x7.9m SE rear wing (garage/rear-porch mass). Model is the apartment block
    only, front west per caption; SE wing excluded. Manifest match is low-confidence/provisional, but
    address + front-west/south-side photo agree with the block.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000378.py
model_file: models/montana/big_horn/models-by-gers/bded8cdd-af32-4da5-a4f9-5cd40a8a5404.gltf
index: models/montana/big_horn/index.yaml
---

# 91000378 — Reno Apartments

719 N. Custer Ave., Hardin, Big Horn County, Montana.

Status **finished**. GERS `bded8cdd-af32-4da5-a4f9-5cd40a8a5404`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000378.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, brick-bearing-wall, rectangular apartment building
- flared, hipped roof with asphalt shingles
- front elevation is divided into three bays
- pair of 6-over-l, double-hung wood sash units on either side of an 8-over-l, double-hung wood sash unit
- flat roof supported by brick columns shelters the stoop and entry
- second floor sills extend to form a continuous string course

## Footprint mismatch

Moderate-major: Overture ML polygon is L-shaped 23.9x13.8m, merging the 18.8x13.4m apartment block with a 5.0x7.9m SE rear wing (garage/rear-porch mass). Model is the apartment block only, front west per caption; SE wing excluded. Manifest match is low-confidence/provisional, but address + front-west/south-side photo agree with the block.

## Gaps

- Contributing rear garage (photo p.3) is a separate building, not modeled.
- North elevation mirrored from south + text; rear porch form/siding simplified (re-sided, altered).
- Eave 7.1m/ridge 9.7m/chimney 10.57m by photo proportion; ML 5.30m and manifest eave/total pair rejected as mutually impossible.
- Iteration 1-2 scratch renders were cleaned from shared scratch by a concurrent batch before copying; iteration findings recorded below, final-iteration renders retained.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
