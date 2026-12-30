---
nrhp_ref: '86000683'
nrhp_refs_all:
- '86000683'
name: US Post Office--Dillon Main
state: montana
county: Beaverhead
county_slug: beaverhead
city: Dillon
address: 117 S. Idaho St.
gers_id: 22a5c24b-5518-4ae5-a8ee-09237654fa20
status: finished
publishable: true
held_reason: null
lon: -112.63834096000001
lat: 45.216057660000004
eave_height_m: 7.32
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000683.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000683.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000683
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
  footprint_mismatch: Footprint rectangle 22.7x29.1m includes original + 1963 rear addition (split at
    v=+5.0 inferred from side-bay rhythm/photos); terrace/steps and NE loading platform project beyond
    footprint per text/photo. Height parapet 9.7m photo ratio vs Overture ML 7.32m rejected - flagged.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000683.py
model_file: models/montana/beaverhead/models-by-gers/22a5c24b-5518-4ae5-a8ee-09237654fa20.gltf
index: models/montana/beaverhead/index.yaml
anchor:
  lon: -112.63834096000001
  lat: 45.216057660000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000005f2118acdd285cc04bf95ae1a79b4640c13bf9f4d8285cc006312b6fa29b4640819df6efd5285cc0f299ec9fa79b46401f8315a7da285cc0a2a24511ad9b46405f2118acdd285cc04bf95ae1a79b4640
  bbox:
  - -112.6385298
  - 45.2158946
  - -112.6380577
  - 45.2162191
  index_anchor_offset_m: 3.7
---

# 86000683 — US Post Office--Dillon Main

117 S. Idaho St., Dillon, Beaverhead County, Montana.

Status **finished**. GERS `22a5c24b-5518-4ae5-a8ee-09237654fa20`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000683.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story red brick structure on a raised basement
- five bayed facade is flat
- round-arched Palladian windows which flank each side of the round-arched entry bay
- roof is flat, built-up tar composition
- front facade (southeast) is symmetrical, classically proportioned and flat
- sandstone-faced (painted) terrace extends eight feet forward of the main facade

## Footprint mismatch

Footprint rectangle 22.7x29.1m includes original + 1963 rear addition (split at v=+5.0 inferred from side-bay rhythm/photos); terrace/steps and NE loading platform project beyond footprint per text/photo. Height parapet 9.7m photo ratio vs Overture ML 7.32m rejected - flagged.

## Gaps

- Bronze frieze lettering not modeled (blank frieze).
- Original/addition depth split inferred; rear/side addition fenestration per text, not photo-verified.
- Handicapped ramp, metal shed at north corner simplified/omitted; chimney from photo p.3 only.
- Fan-pattern entry panel simplified to fanlight bar.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
