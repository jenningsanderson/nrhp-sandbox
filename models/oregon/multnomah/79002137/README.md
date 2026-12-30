---
nrhp_ref: '79002137'
nrhp_refs_all:
- '79002137'
name: Nicholas-Lang House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2030 SW Vista Ave.
gers_id: b1917c69-5f30-4306-9448-c3b7f6c5c222
status: finished
publishable: true
held_reason: null
lon: -122.6971441
lat: 45.5121068
eave_height_m: 9.0
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002137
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
source_script: pipeline/manual/79002137.py
model_file: models/oregon/multnomah/models-by-gers/b1917c69-5f30-4306-9448-c3b7f6c5c222.gltf
index: models/oregon/multnomah/index.yaml
---

# 79002137 — Nicholas-Lang House

2030 SW Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b1917c69-5f30-4306-9448-c3b7f6c5c222`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002137.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002137 — Nicholas-Lang House, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 3st Queen Anne wood/stone basement asymmetrical roof, pyramidal observation tower, wrap veranda/porch, bays, massive W end chimney, flare-top chimneys; photo N/W historic
Model: eave 9.0m total 12.8m, rooted in Overture footprint/GERS b1917c69-5f30-4306-9448-c3b7f6c5c222 (395m2), bespoke script pipeline/manual/79002137.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/79002137.py; models/oregon/by-gers/b1917c69-5f30-4306-9448-c3b7f6c5c222/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/79002137.py`: observation tower REMOVED c.1924 per S7: no new tower; wrap veranda + massive end chimney instead.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
