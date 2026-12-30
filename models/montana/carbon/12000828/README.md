---
nrhp_ref: '12000828'
nrhp_refs_all:
- '12000828'
name: Montana, Wyoming and Southern Railroad Depot
state: montana
county: Carbon
county_slug: carbon
city: Belfry
address: 403 Broadway Ave.
gers_id: 15f8c1db-1f0b-4f1a-8059-8caa656e1fa5
status: finished
publishable: true
held_reason: null
lon: -109.01048485714286
lat: 45.143218999999995
eave_height_m: 5.0
total_height_m: 7.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000828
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
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/12000828.py
model_file: models/montana/carbon/models-by-gers/15f8c1db-1f0b-4f1a-8059-8caa656e1fa5.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -109.01048485714286
  lat: 45.143218999999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000ee7bd45faf405bc08141d2a75592464006bea25baf405bc07172bf4351924640c8d2872ea8405bc042ee224c51924640b090b932a8405bc0c7b94db857924640732a1900aa405bc0c7b94db857924640732a1900aa405bc051bd35b055924640ee7bd45faf405bc08141d2a755924640
  bbox:
  - -109.010704
  - 45.143105
  - -109.010265
  - 45.143302
  index_anchor_offset_m: 5.14
---

# 12000828 — Montana, Wyoming and Southern Railroad Depot

403 Broadway Ave., Belfry, Carbon County, Montana.

Status **finished**. GERS `15f8c1db-1f0b-4f1a-8059-8caa656e1fa5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000828.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 114' x 40' rectangular-plan, hip roof, walls clad in wood shingles, sandstone foundation
- gable dormers over original eyebrow dormers central each quadrant; overhanging eaves, brackets, diamond frieze/octagon upper/square butt lower shingles, four brick chimneys
- south tripled windows separated by entries, freight double doors west, paneled doors multi-lite transoms, boarded windows
- east living quarters + north extension full-height sandstone daylight basement, tripled 35-lite, shed porch
- west ticket office projecting south of center, baggage double doors north; extension casement ribbons

## Gaps

- Footprint depth 14.8m vs text 40ft=12.2m oversized; footprint kept.
- Gable dormers present state over original eyebrows; ticket-office bay approximate; boarded/glazed mix inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
