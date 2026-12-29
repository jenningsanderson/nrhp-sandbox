---
nrhp_ref: '07001363'
nrhp_refs_all:
- '07001363'
name: First National Bank of Geraldine
state: montana
county: Chouteau
county_slug: chouteau
city: Geraldine
address: 311 Main St.
gers_id: 9552c19d-e709-4b1a-a8df-be730a77cef1
status: finished
publishable: true
held_reason: null
lon: -110.2654989
lat: 47.6024369
eave_height_m: 3.19
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001363
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/07001363.py
model_file: models/montana/chouteau/models-by-gers/9552c19d-e709-4b1a-a8df-be730a77cef1.gltf
index: models/montana/chouteau/index.yaml
---

# 07001363 — First National Bank of Geraldine

311 Main St., Geraldine, Chouteau County, Montana.

Status **finished**. GERS `9552c19d-e709-4b1a-a8df-be730a77cef1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001363.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, rectangular, brick-veneered Neoclassical building
- triangular pediment above the entry door
- ornate dentilled wood cornice defines the roof-wall junction
- Six evenly-spaced openings grace the original building's north elevation at both the first and second stories
- 1987 addition's north elevation also features evenly-spaced window openings and recessed panels above the water table
- addition is two stories at its west half, and a single story to the east

## Gaps

- Heights estimated from photo proportions; no dimension in text.
- Addition width setback (0.95m north) and 2-story/1-story split at footprint midpoint inferred from text+photos; footprint rectangle is uniform width.
- Sign lettering not modeled (panel only); skylight form simplified to hipped cap.
- South elevations unfenestrated per text; neighbor building not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
