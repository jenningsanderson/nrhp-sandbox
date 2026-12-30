---
nrhp_ref: '85003038'
nrhp_refs_all:
- '85003038'
name: Nasburg--Lockhart House
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 687 N. Third St.
gers_id: 881320ae-18c7-4a3d-8dfe-eb5da4c1969c
status: finished
publishable: true
held_reason: null
lon: -124.2151027888889
lat: 43.371959222222216
eave_height_m: 8.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003038.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003038.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003038
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85003038.py
model_file: models/oregon/coos/models-by-gers/881320ae-18c7-4a3d-8dfe-eb5da4c1969c.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.2151027888889
  lat: 43.371959222222216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000006ce05861c40d5fc062eaf8799daf45409570d701c60d5fc0386b4b789daf45406bf12900c60d5fc07bf07fec9aaf45402af1ca3fc40d5fc03a2f04ef9aaf454060915f3fc40d5fc010f80d5d9aaf454002ee1e45c20d5fc064f668609aaf4540c02ca347c20d5fc0c1d88c1d9eaf45403640c461c40d5fc06eda311a9eaf45406ce05861c40d5fc062eaf8799daf4540
  bbox:
  - -124.2152104
  - 43.3718983
  - -124.2149823
  - 43.3720128
  index_anchor_offset_m: 0.74
---

# 85003038 — Nasburg--Lockhart House

687 N. Third St., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `881320ae-18c7-4a3d-8dfe-eb5da4c1969c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003038.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003038 — Nasburg--Lockhart House, Coos Bay**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2.5st Italianate T-plan balloon frame, wide bracketed eaves paneled frieze, tall 2/2 windows hooded consoles, central E porch, polygonal S bay, gable windows; photo E front
Model: eave 8.2m total 10.6m, rooted in Overture footprint/GERS 881320ae-18c7-4a3d-8dfe-eb5da4c1969c (200m2), bespoke script pipeline/manual/85003038.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/85003038.py; models/oregon/by-gers/881320ae-18c7-4a3d-8dfe-eb5da4c1969c/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/85003038.py`: bracketed eave/frieze band, central porch, polygonal bay, tall hooded windows.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
