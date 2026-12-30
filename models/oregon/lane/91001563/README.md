---
nrhp_ref: '91001563'
nrhp_refs_all:
- '91001563'
name: Chi Psi Fraternity House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1018 Hilyard St.
gers_id: 45a59029-20bc-4000-9851-5ea3b392544e
status: finished
publishable: true
held_reason: null
lon: -123.08244607222224
lat: 44.04860312777778
eave_height_m: 7.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001563
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/91001563.py
model_file: models/oregon/lane/models-by-gers/45a59029-20bc-4000-9851-5ea3b392544e.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08244607222224
  lat: 44.04860312777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000012000000c4c3c59b46c55ec036d88aec3906464098a839d44ac55ec0125ecce0390646407a4a73d04ac55ec0d2d6d2ed36064640646d9dc948c55ec0e413b2f336064640708e84c748c55ec04a552470350646408832af7e47c55ec09d537f73350646401df2857f47c55ec03227c34c36064640a08e22c646c55ec05ba6704e36064640354ef9c646c55ec025d52df13606464018c8581245c55ec0a25236f63606464036261f1645c55ec095b2b1b739064640b3ebde8a44c55ec0bf315fb939064640130b218c44c55ec0b86eefbf3a064640a7caf78c44c55ec059f0ec3c3b06464030945d7a45c55ec09ab1683a3b0646406534f27945c55ec0ee258dd13a06464059839c9c46c55ec02fe708cf3a064640c4c3c59b46c55ec036d88aec39064640
  bbox:
  - -123.0826922
  - 44.0485058
  - -123.0823085
  - 44.0486828
  index_anchor_offset_m: 5.72
---

# 91001563 — Chi Psi Fraternity House

1018 Hilyard St., Eugene, Lane County, Oregon.

Status **finished**. GERS `45a59029-20bc-4000-9851-5ea3b392544e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001563.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- 1968 addition merged in footprint mass
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001563 Chi Psi Fraternity House — REVIEW**

Status: **publishable**

Evidence: Text+photos stucco English Cottage French doors gables dormers.

Iteration (render1 -> render2, vs photos/text): Render1 wing gables high; lowered. Render2 south vs photo.

Gaps: 1968 addition merged.

Script: `pipeline/manual/91001563.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
