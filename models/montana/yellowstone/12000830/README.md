---
nrhp_ref: '12000830'
nrhp_refs_all:
- '12000830'
name: Garfield School
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 3212 1st Ave., S.S
gers_id: 521f7b4c-dd79-4bcf-a1a4-7da34df60286
status: finished
publishable: true
held_reason: null
lon: -108.5088344
lat: 45.7764987
eave_height_m: 6.88
total_height_m: 14.36
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000830.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000830.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000830
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor/moderate: Overture polygon is the whole L-shaped complex on Billings'' rotated
    grid (edges 34/124 deg) and decomposes cleanly in local u=NE/v=NW frame into west wing + west projection
    + 1948 north wing + recessed east gym block + central-east and south-of-1948 projections; model masses
    follow the polygon. South-end steps simplified; 1-story gym entrance projection at east end extends
    ~1.9m b…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/12000830.py
model_file: models/montana/yellowstone/models-by-gers/521f7b4c-dd79-4bcf-a1a4-7da34df60286.gltf
index: models/montana/yellowstone/index.yaml
---

# 12000830 — Garfield School

3212 1st Ave., S.S, Billings, Yellowstone County, Montana.

Status **finished**. GERS `521f7b4c-dd79-4bcf-a1a4-7da34df60286`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000830.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story plus daylit basement, brick masonry Garfield School
- roughly 60,000 square foot building was built in three phases
- present building comprises the 1920, 1934, and 1948 additions
- L-shaped plan with central circulation core
- central bay features a stepped parapet with decorative terracotta
- recessed terracotta niche featuring an urn and scroll

## Footprint mismatch

Minor/moderate: Overture polygon is the whole L-shaped complex on Billings' rotated grid (edges 34/124 deg) and decomposes cleanly in local u=NE/v=NW frame into west wing + west projection + 1948 north wing + recessed east gym block + central-east and south-of-1948 projections; model masses follow the polygon. South-end steps simplified; 1-story gym entrance projection at east end extends ~1.9m beyond polygon east edge per photo p.9. ML height 6.88m rejected (see gaps).

## Gaps

- Height estimated from photo proportion; Overture ML 6.88m rejected as too low for 2 stories + daylit basement + parapet (parapet 9.6m, stepped centre 11.45m, chimneys 14.36m).
- Fenestration counts simplified from text (west 11 openings/floor, east 18, 1948 north 8+8 + 6 gym) - grouped windows approximated, not every opening placed.
- Minor projections (south-end steps, basement window wells, ramp at east entrance) simplified or omitted.
- Window opaque-panel treatment follows nomination-era photos; original 6/1 sash not modeled.
- Large model file (~414KB) due to complex massing/fenestration geometry.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
