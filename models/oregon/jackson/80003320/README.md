---
nrhp_ref: '80003320'
nrhp_refs_all:
- '80003320'
name: Perozzi, Domingo, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 88 Granite St.
gers_id: cef5ddd4-d134-4bb9-8b20-3d0ac780463d
status: held
publishable: false
held_reason: HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan
lon: -122.7173821
lat: 42.1955334
eave_height_m: 7.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003320
quality:
  verdict: held
  held_reason: HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination
    plan'
sculpt: sculpt.py
source_script: pipeline/manual/80003320.py
model_file: models/oregon/jackson/models-by-gers/cef5ddd4-d134-4bb9-8b20-3d0ac780463d.gltf
index: models/oregon/jackson/index.yaml
---

# 80003320 — Perozzi, Domingo, House

88 Granite St., Ashland, Jackson County, Oregon.

Status **held** — held: HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan. GERS `cef5ddd4-d134-4bb9-8b20-3d0ac780463d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003320.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003320 — Perozzi, Domingo, House, Ashland**

Verdict: held — HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2st 30x45ft central hall, hip main roof small central front gable patterned shingles, inset 2-level front porches turned posts arcade, frieze; historic view. HELD footprint 314m2 vs 125m2 plan
Model: eave 7.8m total 10.4m, rooted in Overture footprint/GERS cef5ddd4-d134-4bb9-8b20-3d0ac780463d (314m2), bespoke script pipeline/manual/80003320.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/80003320.py; models/oregon/by-gers/cef5ddd4-d134-4bb9-8b20-3d0ac780463d/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/80003320.py`: held confirmed: inset 2-level front porch arcade + central front gable.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **held** — HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
