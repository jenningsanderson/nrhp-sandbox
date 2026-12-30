---
nrhp_ref: '91001552'
nrhp_refs_all:
- '91001552'
name: Michos, Thomas, House
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 4400 SW. Scholls Ferry Rd.
gers_id: b8946eac-2a03-477b-b7d8-8694e052a5db
status: finished
publishable: true
held_reason: null
lon: -122.7454966
lat: 45.4887068
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001552.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001552.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001552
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
source_script: pipeline/manual/91001552.py
model_file: models/oregon/washington/models-by-gers/b8946eac-2a03-477b-b7d8-8694e052a5db.gltf
index: models/oregon/washington/index.yaml
---

# 91001552 — Michos, Thomas, House

4400 SW. Scholls Ferry Rd., Portland, Washington County, Oregon.

Status **finished**. GERS `b8946eac-2a03-477b-b7d8-8694e052a5db`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001552.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001552 — Michos, Thomas, House, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: English Cottage/Elizabethan stucco long gable plan 90x45ft intersecting gabled wings, wood shingle roof, 2 front gable dormers, 3-sided bays, exterior chimney, multi-pane casements; photo aerial+front
Model: eave 5.6m total 8.6m, rooted in Overture footprint/GERS b8946eac-2a03-477b-b7d8-8694e052a5db (287m2), bespoke script pipeline/manual/91001552.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/91001552.py; models/oregon/by-gers/b8946eac-2a03-477b-b7d8-8694e052a5db/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/91001552.py`: intersecting front gabled wings + conical bay roof; stucco/red sash accent.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
