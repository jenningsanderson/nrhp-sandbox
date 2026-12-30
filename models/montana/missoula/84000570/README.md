---
nrhp_ref: '84000570'
nrhp_refs_all:
- '84000570'
name: Forkenbrock Funeral Home
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 234 E. Pine St.
gers_id: 3f145eac-e391-4033-9428-f022738131cf
status: finished
publishable: true
held_reason: null
lon: -113.9905474
lat: 46.87263266
eave_height_m: 6.5
total_height_m: 9.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000570
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/84000570.py
model_file: models/montana/missoula/models-by-gers/3f145eac-e391-4033-9428-f022738131cf.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.9905474
  lat: 46.87263266
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000af384140637f5cc0d355702eb46f47404fc87322667f5cc0328683ceb56f47401262d3ef677f5cc0594634cbaf6f47405b90d211657f5cc08fd5f72bae6f4740af384140637f5cc0d355702eb46f4740
  bbox:
  - -113.9907188
  - 46.8725028
  - -113.9904328
  - 46.8727358
  index_anchor_offset_m: 2.64
---

# 84000570 — Forkenbrock Funeral Home

234 E. Pine St., Missoula, Missoula County, Montana.

Status **finished**. GERS `3f145eac-e391-4033-9428-f022738131cf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000570.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large, two and one-half story, hipped roofed building with Colonial Revival stylistic influences
- large east exterior wall chimney extends through the eave and has a sloped pent
- roof is punctuated by four, hipped dormers with geometric paned windows
- flat portico on wrought iron posts and topped with a wrought iron railing
- attached porte-cochere supported by wrought iron posts
- attached single story rear garage has two bays with wood paneled overhead doors, and a truncated hipped roof

## Gaps

- Main-block/garage-wing split (front 14.5m of 22m footprint depth) inferred from text+photos; OSM rectangle is union.
- Dormer placement (front/east/west/rear) from text count of four; photo p.1 shows central front dormer, others partly obscured.
- Garage door face (east) inferred from photo p.7; porte-cochere position at main/wing junction approximate.
- Stained-glass geometric pattern simplified to mullioned arch; iron railing simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
