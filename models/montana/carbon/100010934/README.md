---
nrhp_ref: '100010934'
nrhp_refs_all:
- '100010934'
name: Regis Grocery
state: montana
county: Carbon
county_slug: carbon
city: Red Lodge
address: 501 Word Ave South
gers_id: ecc1b296-0e14-43bd-87f2-4ab618212902
status: finished
publishable: true
held_reason: null
lon: -109.2499636
lat: 45.1817998
eave_height_m: 5.0
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010934.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010934.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010934
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: OSM rectangle 21.26x9.62m has a square SW corner; the actual Streamline
    Moderne corner is curved. Model curves the corner (r=3.6m) inside the footprint, so the modeled plan
    is slightly smaller than the polygon at the corner. Long E-W axis, west face to Word Ave, entrance
    at curved SW corner.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100010934.py
model_file: models/montana/carbon/models-by-gers/ecc1b296-0e14-43bd-87f2-4ab618212902.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -109.2499636
  lat: 45.1817998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000004d69fd2d01505bc05a47551344974640856055bdfc4f5bc05a47551344974640856055bdfc4f5bc0295b24ed469746404d69fd2d01505bc0295b24ed469746404d69fd2d01505bc05a47551344974640
  bbox:
  - -109.250072
  - 45.181765
  - -109.249801
  - 45.181852
  index_anchor_offset_m: 2.33
---

# 100010934 — Regis Grocery

501 Word Ave South, Red Lodge, Carbon County, Montana.

Status **finished**. GERS `ecc1b296-0e14-43bd-87f2-4ab618212902`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010934.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- striking example of the Streamlined Moderne architectural style (Historic Montana)
- Its smooth stucco walls, sleek curved parapet, and original metal-framed ribbon windows (Historic Montana)
- adding the colorful REGIS GROCERY neon sign above the entrance (Historic Montana, 1950)
- Joe and Viola Regis constructed this corner grocery store in 1942 (Historic Montana)

## Footprint mismatch

Minor: OSM rectangle 21.26x9.62m has a square SW corner; the actual Streamline Moderne corner is curved. Model curves the corner (r=3.6m) inside the footprint, so the modeled plan is slightly smaller than the polygon at the corner. Long E-W axis, west face to Word Ave, entrance at curved SW corner.

## Gaps

- NPS NOT DIGITIZED: Text and Photos PDFs both 1,965-byte 'Unknown Asset' placeholders (listed 2024); sculpted from Historic Montana text + corner photos viewed, not nomination Section 7/photos
- REGIS GROCERY neon sign lettering and vertical CAFE lettering omitted (blank dark panels); sign is 1950 addition per text
- Heights from photo proportion (parapet 4.4m, curved sign parapet 5.5m); manifest area-default total 7.57m rejected as too high
- East/north elevations inferred plain stucco with few openings

## Judge / review summary

_No judge/review summary recorded in index.yaml._
