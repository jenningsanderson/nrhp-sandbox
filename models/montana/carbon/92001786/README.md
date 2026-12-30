---
nrhp_ref: '92001786'
nrhp_refs_all:
- '92001786'
name: Rahrer, Francis, House
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 309 School St.
gers_id: 1b8aa29e-bd42-4c5e-8342-71101ebfc881
status: finished
publishable: true
held_reason: null
lon: -108.91125341428572
lat: 45.39312061428571
eave_height_m: 3.32
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001786.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001786.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001786
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001786.py
model_file: models/montana/carbon/models-by-gers/1b8aa29e-bd42-4c5e-8342-71101ebfc881.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.91125341428572
  lat: 45.39312061428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000012818f66513a5bc046b98f3754b24640b2135e82533a5bc040b4a04154b24640298c7791533a5bc073501d064eb2464024905c48513a5bc0e49535fb4db24640bf54223f513a5bc06b2519de51b2464024be6e6c513a5bc000e5efde51b2464012818f66513a5bc046b98f3754b24640
  bbox:
  - -108.9113506
  - 45.3930048
  - -108.9112089
  - 45.3931963
  index_anchor_offset_m: 6.5
---

# 92001786 — Rahrer, Francis, House

309 School St., Fromberg, Carbon County, Montana.

Status **finished**. GERS `1b8aa29e-bd42-4c5e-8342-71101ebfc881`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001786.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- FLAGGED footprint mismatch: ML polygon y-10.39..10.78; house sculpted south of east step y=2.72, ML north block excluded as separate garage (text: behind house NW corner) merged by ML.
- Eave 3.4m (~Overture ML 3.32m), ridge 6.0m by photo p.1 ratio. Enclosed (1937) porch modeled, not 1936 open porch p.7.
- East/west/north window positions partly inferred from pp.3/7 rhythm; knee braces simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
