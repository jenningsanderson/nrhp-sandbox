---
nrhp_ref: '87002311'
nrhp_refs_all:
- '87002311'
name: Hines House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 420 W. College
gers_id: 6ba5f7bb-15b6-4258-81f4-43ce515af6fc
status: finished
publishable: true
held_reason: null
lon: -111.04342864
lat: 45.671032159999996
eave_height_m: 5.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002311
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
  footprint_mismatch: 'Minor: Overture rectangle 8.4x12.9m fits house+porch well; porch/main split and
    porch width (west/centre of front) interpreted from photo. Height mismatch flagged separately: Overture
    ML 5.1m treated as approx total, eave 3.55m/ridge 5.9m by photo proportion.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002311.py
model_file: models/montana/gallatin/models-by-gers/6ba5f7bb-15b6-4258-81f4-43ce515af6fc.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.04342864
  lat: 45.671032159999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000005e995c31c8c25bc0f78b7ed9e2d5464017940e7bc6c25bc06e0498e8e2d5464083eb408cc6c25bc09c621faee6d54640c9f08e42c8c25bc025ea059fe6d546405e995c31c8c25bc0f78b7ed9e2d54640
  bbox:
  - -111.0434729
  - 45.6709854
  - -111.0433643
  - 45.6711023
  index_anchor_offset_m: 1.51
---

# 87002311 — Hines House

420 W. College, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `6ba5f7bb-15b6-4258-81f4-43ce515af6fc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002311.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached, one-story, single family residence
- gable roofed glassed-in front porch with side access
- battered columns covered with pebble finish stucco
- frame construction finished in bevel wood siding with wooden shingles in the gable end
- raised concrete foundation
- gable roof is covered with brown asphalt shingles

## Footprint mismatch

Minor: Overture rectangle 8.4x12.9m fits house+porch well; porch/main split and porch width (west/centre of front) interpreted from photo. Height mismatch flagged separately: Overture ML 5.1m treated as approx total, eave 3.55m/ridge 5.9m by photo proportion.

## Gaps

- West/rear fenestration inferred (single photo view looking south)
- Porch interior/front-door position behind glazing inferred
- Detached one-bay garage (outbuilding) not modeled
- Wall colour from B&W photo + siding description only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
