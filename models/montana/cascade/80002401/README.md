---
nrhp_ref: '80002401'
nrhp_refs_all:
- '80002401'
name: Cascade County Courthouse
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 415 2nd Ave., N.
gers_id: 88d4d0ef-0481-419f-a1db-1403fa2f2cd7
status: finished
publishable: true
held_reason: null
lon: -111.29986318000002
lat: 47.50812732
eave_height_m: 10.34
total_height_m: 41.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002401.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002401.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002401
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint fits text dimensions (44.9x32.6m vs 150x110ft). Height mismatch flagged:
    Overture ML height 10.34m is below the top-floor windows in nomination photos and was rejected; cornice
    19.2m estimated by photo proportion against the text statue-top height 135ft/41.1m (cornice figure
    OCR-illegible in cached text).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002401.py
model_file: models/montana/cascade/models-by-gers/88d4d0ef-0481-419f-a1db-1403fa2f2cd7.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.29986318000002
  lat: 47.50812732
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000054a9d9032dd35bc05e3354200ec1474031c802cb36d35bc088e013460ec14740f01d90df36d35bc045b4c29904c1474013ff66182dd35bc01b07037404c1474054a9d9032dd35bc05e3354200ec14740
  bbox:
  - -111.3002242
  - 47.5079484
  - -111.2996225
  - 47.5082481
  index_anchor_offset_m: 5.55
---

# 80002401 — Cascade County Courthouse

415 2nd Ave., N., Great Falls, Cascade County, Montana.

Status **finished**. GERS `88d4d0ef-0481-419f-a1db-1403fa2f2cd7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002401.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Constructed of grey sand-stone quarried six miles southwest of Great Falls
- The main entrance faces south with the building facing east and west 150 feet and 110 feet north and south
- above the main structure is a copper-domed tower surmounted by a Statue of Justice, the top of which is 135 feet above grade
- pure French Renaissance with slight modifications
- Each side of the building displays large entrances with the main entrance having a series of stairs leading to a marble columned portico

## Footprint mismatch

Footprint fits text dimensions (44.9x32.6m vs 150x110ft). Height mismatch flagged: Overture ML height 10.34m is below the top-floor windows in nomination photos and was rejected; cornice 19.2m estimated by photo proportion against the text statue-top height 135ft/41.1m (cornice figure OCR-illegible in cached text).

## Gaps

- Cornice height estimated from photo proportion; nomination text figure is OCR-illegible in the cached extraction
- Statue of Justice is an abstract robed figure with scales bar/sword, not a sculptural likeness
- Window counts in recessed bays between pavilions inferred from partly tree-obscured elevation photos
- Interior rotunda/inner dome not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
