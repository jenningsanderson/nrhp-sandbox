---
nrhp_ref: '87001813'
nrhp_refs_all:
- '87001813'
name: Colburn House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 607 W. Lamme
gers_id: f01eda73-b841-4328-a6e8-156c75dae69e
status: finished
publishable: true
held_reason: null
lon: -111.04544117999998
lat: 45.68147004
eave_height_m: 7.7
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001813.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001813.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001813
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001813.py
model_file: models/montana/gallatin/models-by-gers/f01eda73-b841-4328-a6e8-156c75dae69e.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.04544117999998
  lat: 45.68147004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 0103000000010000000500000047fc2f7ce9c25bc01969f34938d7464001fa7dffe6c25bc01364045438d7464025743c0be7c25bc05e0311983dd74640a0168387e9c25bc0cf48298d3dd7464047fc2f7ce9c25bc01969f34938d74640
  bbox:
  - -111.0455035
  - 45.6814053
  - -111.045349
  - 45.6815672
  index_anchor_offset_m: 2.13
---

# 87001813 — Colburn House

607 W. Lamme, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `f01eda73-b841-4328-a6e8-156c75dae69e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001813.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached, one-and-one half story, single family residence has a T-shaped plan
- open flat roofed front porch that originally had a balcony above
- central door with double round-headed glass set in the central cross-gable
- balustrade of the balcony has been removed except for the two corner posts
- central front entrance flanked by tripart windows
- frame construction is finished with brick veneer and rest on a brick foundation

## Gaps

- FOOTPRINT MISMATCH: Overture/OSM plain rectangle 11.8x17.8m vs text T-shaped plan; T sculpted inside footprint (full-width front block + narrower rear stem), rear footprint corners empty.
- Text 'rear, south extension' conflicts with photo caption p.2 'looking N' (front south); rear stem modeled north, dormers on its east/west slopes inferred.
- Heights eave 4.1m/ridge 7.5m, Overture 7.7m total consistent.
- Fish-scale shingles and leaded transom simplified (material/accent only); side/rear fenestration inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
