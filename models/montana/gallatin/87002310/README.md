---
nrhp_ref: '87002310'
nrhp_refs_all:
- '87002310'
name: Harris House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 502 W. Mendenhall
gers_id: 09bd7002-e4db-4064-8928-7606eca3b33e
status: finished
publishable: true
held_reason: null
lon: -111.04403906
lat: 45.680103540000005
eave_height_m: 7.9
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002310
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
  footprint_mismatch: Overture footprint 11.5x15.5m used as-is but text says 'basically square plan';
    depth may include rear addition - flagged, model follows footprint with front cross-gable/porch/bay
    per photo.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002310.py
model_file: models/montana/gallatin/models-by-gers/09bd7002-e4db-4064-8928-7606eca3b33e.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.04403906
  lat: 45.680103540000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000f4925a83d2c25bc02a9c93cd0bd7464019e8da17d0c25bc0185fb4c70bd7464007abfb11d0c25bc0c853a06010d74640e2557b7dd2c25bc0da907f6610d74640f4925a83d2c25bc02a9c93cd0bd74640
  bbox:
  - -111.0440987
  - 45.680047
  - -111.0439496
  - 45.680188
  index_anchor_offset_m: 1.93
---

# 87002310 — Harris House

502 W. Mendenhall, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `09bd7002-e4db-4064-8928-7606eca3b33e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002310.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-and-one-half story, single-family, cast concrete block residence
- engaged porch recessed into the front, northeastern corner
- gable overdoor and Doric column porch supports
- half hexagonal bay on the first story on the east elevation
- triplet of one-over-one double hung windows with a small, wooden half circle above the center window
- decorative wood shingles in the gable ends

## Footprint mismatch

Overture footprint 11.5x15.5m used as-is but text says 'basically square plan'; depth may include rear addition - flagged, model follows footprint with front cross-gable/porch/bay per photo.

## Gaps

- Only one nomination photo (NE view looking SW); west/south fenestration inferred
- Footprint depth 15.5m vs text 'basically square plan' - rear massing unverified
- Concrete block color from B&W photo + material, not color evidence

## Judge / review summary

_No judge/review summary recorded in index.yaml._
