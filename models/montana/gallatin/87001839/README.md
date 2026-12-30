---
nrhp_ref: '87001839'
nrhp_refs_all:
- '87001839'
name: Methodist Episcopal Church
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 121 S. Willson
gers_id: 42417ea9-0372-4b79-a4f7-eabc07287beb
status: finished
publishable: true
held_reason: null
lon: -111.0391042
lat: 45.67751012
eave_height_m: 6.5
total_height_m: 20.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001839.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001839.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001839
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
  footprint_mismatch: Footprint is whole-complex rectangle 39.1x28.2m used as outer bounds; internal partition
    (nave south strip, tower east, north addition, NW flat block, west office) interpreted from text+photo,
    not surveyed. Entry porch projects east beyond nave face within footprint. Nave eave 6.8 (manifest
    area-default), ridge 12.0, spire finial 20.5 by photo - manifest total 12.62 rejected.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001839.py
model_file: models/montana/gallatin/models-by-gers/42417ea9-0372-4b79-a4f7-eabc07287beb.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.0391042
  lat: 45.67751012
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000d82d02637dc25bc047b071fdbbd64640aa317c9f85c25bc005eff5ffbbd646400951bea085c25bc07a9adda4b3d64640374d44647dc25bc0bc5b59a2b3d64640d82d02637dc25bc047b071fdbbd64640
  bbox:
  - -111.039406
  - 45.677357
  - -111.038903
  - 45.6776123
  index_anchor_offset_m: 4.82
---

# 87001839 — Methodist Episcopal Church

121 S. Willson, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `42417ea9-0372-4b79-a4f7-eabc07287beb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001839.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1873 large, one-story gable roof brick portion located at the corner of W. Olive and S. Willson Avenues
- 1905 three-story, square bell tower with pyramidal roof topped with a decorative finial
- 1905-1906, two-story, flat roofed addition
- two 10-panel double-door entrances on the east facade
- small, gable roofed, brick entryway that protrudes from the facade
- windows of the original church portion are stained glass set in large, Gothic-arched openings with pilasters between

## Footprint mismatch

Footprint is whole-complex rectangle 39.1x28.2m used as outer bounds; internal partition (nave south strip, tower east, north addition, NW flat block, west office) interpreted from text+photo, not surveyed. Entry porch projects east beyond nave face within footprint. Nave eave 6.8 (manifest area-default), ridge 12.0, spire finial 20.5 by photo - manifest total 12.62 rejected.

## Gaps

- Partition of 39.1x28.2m rectangle into nave/tower/north addition/NW block/west office is interpretation; only SE photo viewpoint available.
- NW block massing/fenestration inferred to fill footprint; may include later additions not described.
- Rose window tracery simplified; stained-glass color single accent.
- Heights by photo proportion; no measured heights in text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
