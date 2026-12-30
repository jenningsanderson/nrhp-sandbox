---
nrhp_ref: '100009462'
nrhp_refs_all:
- '100009462'
name: Parker, J. J. and Hazel, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2911 NW Raleigh Street
gers_id: d28d082f-2acc-47c8-89a9-6f46e9b22ce4
status: finished
publishable: true
held_reason: null
lon: -122.7112549
lat: 45.5340158
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009462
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
source_script: pipeline/manual/100009462.py
model_file: models/oregon/multnomah/models-by-gers/d28d082f-2acc-47c8-89a9-6f46e9b22ce4.gltf
index: models/oregon/multnomah/index.yaml
---

# 100009462 — Parker, J. J. and Hazel, House

2911 NW Raleigh Street, Portland, Multnomah County, Oregon.

Status **finished**. GERS `d28d082f-2acc-47c8-89a9-6f46e9b22ce4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009462.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100009462 — Parker, J. J. and Hazel, House, Portland**

Verdict: publishable
Source: Substitute nomination via Oregon SHPO Heritage Data / web copy, labelled in metadata (NPS PDF returned placeholder, not digitized); text read + photos viewed in substitute
Evidence: SUBSTITUTE OR-SHPO: Colonial Revival 2st wood lap siding bell-cast hip wide eaves, symmetrical S facade broken-pediment door, bay windows S/W, shutters, 2 red brick chimneys, rear additions; photos in nomination
Model: eave 6.6m total 9.4m, rooted in Overture footprint/GERS d28d082f-2acc-47c8-89a9-6f46e9b22ce4 (225m2), bespoke script pipeline/manual/100009462.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/100009462.py; models/oregon/by-gers/d28d082f-2acc-47c8-89a9-6f46e9b22ce4/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: substitute OR-SHPO nomination PDF in cache (Section 7 + photos) + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/100009462.py`: broken-pediment entry portico + bay windows + paired chimneys (substitute S7).
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
