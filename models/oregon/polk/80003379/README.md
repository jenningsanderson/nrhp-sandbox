---
nrhp_ref: '80003379'
nrhp_refs_all:
- '80003379'
name: Dallas Tannery
state: oregon
county: Polk
county_slug: polk
city: Dallas
address: 505 SW Levens St.
gers_id: 1535d1c2-50d5-43ea-b417-3a044f33d7d4
status: held
publishable: false
held_reason: Footprint 251 m2 vs nomination 126x103 ft (~1205 m2); partial match needs rematch
lon: -123.3202292
lat: 44.9254615
eave_height_m: 7.2
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003379
quality:
  verdict: held
  held_reason: Footprint 251 m2 vs nomination 126x103 ft (~1205 m2); partial match needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 251 vs ~1205 m2
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80003379.py
model_file: models/oregon/polk/models-by-gers/1535d1c2-50d5-43ea-b417-3a044f33d7d4.gltf
index: models/oregon/polk/index.yaml
---

# 80003379 — Dallas Tannery

505 SW Levens St., Dallas, Polk County, Oregon.

Status **held** — held: Footprint 251 m2 vs nomination 126x103 ft (~1205 m2); partial match needs rematch. GERS `1535d1c2-50d5-43ea-b417-3a044f33d7d4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003379.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

251 vs ~1205 m2

## Gaps

- HELD: footprint 251m2 vs text 126x103ft (~1205m2); partial/one-volume match, outbuildings excluded
- Render1->2 iteration in REVIEW.md

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003379 Dallas Tannery — REVIEW**

Status: **held**

Evidence: Text+photos red shiplap steep gable monitor; footprint partial.

Iteration (render1 -> render2, vs photos/text): Render1 retained held render2.

Gaps: Held footprint far smaller than text.

Script: `pipeline/manual/80003379.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **held**.
