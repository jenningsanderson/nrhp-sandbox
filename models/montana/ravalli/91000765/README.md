---
nrhp_ref: '91000765'
nrhp_refs_all:
- '91000765'
name: Thornton Hospital
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 107 E. Third St.
gers_id: 3b26f958-cb3c-4698-8636-234932f44e95
status: finished
publishable: true
held_reason: null
lon: -114.0925494
lat: 46.5096115
eave_height_m: 6.51
total_height_m: 10.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000765.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000765.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000765
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Footprint 12.0x21.1m vs text main body 36x66ft (11.0x20.1m): main body inset 2.1m
    from N/E footprint edges so veranda sits inside footprint; west sun porch projects ~2.0m beyond west
    footprint edge as photographed (OSM rectangle omits ell). Provisional/low-confidence match.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000765.py
model_file: models/montana/ravalli/models-by-gers/3b26f958-cb3c-4698-8636-234932f44e95.gltf
index: models/montana/ravalli/index.yaml
---

# 91000765 — Thornton Hospital

107 E. Third St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `3b26f958-cb3c-4698-8636-234932f44e95`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000765.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 2^-story, Classical Revival style building
- rectangular mass, covered with a hipped roof
- veranda-like porch with balcony above that wraps two sides
- supported by equidistant Tuscan columns
- symmetrically-placed hipped dormers
- dormers are sided with clapboard and house paired, double-hung windows

## Footprint mismatch

Footprint 12.0x21.1m vs text main body 36x66ft (11.0x20.1m): main body inset 2.1m from N/E footprint edges so veranda sits inside footprint; west sun porch projects ~2.0m beyond west footprint edge as photographed (OSM rectangle omits ell). Provisional/low-confidence match.

## Gaps

- Photo thumbnails tiny; column/dormer detail from text, counts legible only in outline.
- Eave 7.0m photo ratio vs Overture ML 6.51m; ridge 9.9m inferred.
- Fiberglass canopy/ramp, fire escapes (east/south dormer), wheelchair modifications simplified/omitted except south steel fire escape.
- Entry steps simplified; exact stair-from-east geometry not resolved from thumbnail.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
