---
nrhp_ref: '02000671'
nrhp_refs_all:
- '02000671'
name: Oregon State Fair Stadium and Poultry Building Ensemble
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 2330 17th St. NE.
gers_id: d377b9bd-7982-442f-87f5-8e533bc9d470
status: finished
publishable: true
held_reason: null
lon: -123.00775303999998
lat: 44.960086
eave_height_m: 8.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000671.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000671.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000671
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
source_script: pipeline/manual/02000671.py
model_file: models/oregon/marion/models-by-gers/d377b9bd-7982-442f-87f5-8e533bc9d470.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.00775303999998
  lat: 44.960086
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a426b0ef79c05ec09d2f5118ef7a46402c0dfca886c05ec09d2f5118ef7a46402c0dfca886c05ec0c367469ad37a4640a426b0ef79c05ec0c367469ad37a4640a426b0ef79c05ec09d2f5118ef7a4640
  bbox:
  - -123.008219
  - 44.9595826
  - -123.0074424
  - 44.9604216
  index_anchor_offset_m: 11.11
---

# 02000671 — Oregon State Fair Stadium and Poultry Building Ensemble

2330 17th St. NE., Salem, Marion County, Oregon.

Status **finished**. GERS `d377b9bd-7982-442f-87f5-8e533bc9d470`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000671.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000671 — Oregon State Fair Stadium and Poultry Building Ensemble, Salem**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: Stadium 1st Colonial Revival red brick 200x300ft flat roof 2-tier clerestory, W 6-bay portico, arched bays 13 N/S 20 E cast imposts/keystones, parapet; photo arcade (poultry bldg separate, not in footprint)
Model: eave 8.0m total 11.5m, rooted in Overture footprint/GERS d377b9bd-7982-442f-87f5-8e533bc9d470 (5709m2), bespoke script pipeline/manual/02000671.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/02000671.py; models/oregon/by-gers/d377b9bd-7982-442f-87f5-8e533bc9d470/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/02000671.py`: parapet deck cap + two-tier clerestory raised + 6-bay W portico (stadium; poultry bldg separate).
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
