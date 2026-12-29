---
nrhp_ref: '91000737'
nrhp_refs_all:
- '91000737'
name: First Baptist Church
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 402 Church
gers_id: e90fa60d-9ce6-44f6-816d-8fb5fbe51479
status: finished
publishable: true
held_reason: null
lon: -114.0921916
lat: 46.5079095
eave_height_m: 3.12
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000737
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000737.py
model_file: models/montana/ravalli/models-by-gers/e90fa60d-9ce6-44f6-816d-8fb5fbe51479.gltf
index: models/montana/ravalli/index.yaml
---

# 91000737 — First Baptist Church

402 Church, Stevensville, Ravalli County, Montana.

Status **finished**. GERS `e90fa60d-9ce6-44f6-816d-8fb5fbe51479`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000737.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, single-story, gableroofed building with Stick style ornamentation; main entrance faces west
- sided with wood clapboard and the roof covered with wood shingles; coursed rubble stone foundation
- square bell tower at the west end of the gabled roof, topped by a hipped spire, capped with decorative finial and weather vane; base sided with diagonal wood siding, double arches on each side
- decorative vertical, horizontal and diagonal wood accents and fish scale shingles on upper gable ends; circular leaded glass window centered within stick work
- small gable-roofed overdoor; double wooden doors with diamond shaped windows, stained glass transom; small gable dormers cut into eave line above some windows
- 1970s gabled roof addition at rear forming an ell, asphalt shingles, aluminum siding, horizontal 1-by-1 sliding sash

## Gaps

- FOOTPRINT MISMATCH: Overture/OSM polygon 9.8x11.5m/111m2 is 1886 core only; 1970s gabled ell addition (3,000 sq ft, aluminum siding, asphalt roof, S7) not in footprint, flagged not modeled.
- Overture height 3.12m (ML) below eave, superseded by photo-scaled heights.
- East gable fenestration inferred by symmetry (not photographed); diagonal tower siding and stained-glass borders not textured (no photo textures).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
