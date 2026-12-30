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
lon: -108.50861483913043
lat: 45.776508695652176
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
anchor:
  lon: -108.50861483913043
  lat: 45.776508695652176
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000170000007e2df9e989205bc05646239f57e34640a86a27ef88205bc08b112e8958e34640d418631690205bc0f562cd6d67e346409449b2b38d205bc0e20511a969e34640dc40cb048d205bc08f3b003d68e34640ae6c7aab89205bc0c9eb1c5e6be34640efe53e398a205bc0da988d846ce346408644903985205bc0eac3c43071e3464086274fb486205bc06b3a4c4574e34640a86dc32888205bc090e854e872e34640b45dfcc888205bc0f4c1323674e34640d2ad32ae93205bc0ffd604076ae34640deffc70993205bc0ca81c3b068e3464097c3938293205bc0e2395b4068e34640e5c2370392205bc0fc87992265e346400e81c8c793205bc0f75ad07b63e34640b53bffd192205bc0e699f27c61e3464032a59afe91205bc08677144262e3464011f868168d205bc056d0590b58e3464094ed8d6b8d205bc01bb8a8bb57e34640114020868c205bc04be658de55e34640663046248a205bc0a3c9c51858e346407e2df9e989205bc05646239f57e34640
  bbox:
  - -108.5090198
  - 45.776058
  - -108.5081314
  - 45.7769858
  index_anchor_offset_m: 17.08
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
