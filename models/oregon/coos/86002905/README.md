---
nrhp_ref: '86002905'
nrhp_refs_all:
- '86002905'
name: Olsson, Captain Bror W., House
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 631 S. Tenth St.
gers_id: 5e1114e9-f7ae-4182-b6d3-66f4a25dac42
status: finished
publishable: true
held_reason: null
lon: -124.22230418
lat: 43.36310012
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002905.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002905.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002905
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
source_script: pipeline/manual/86002905.py
model_file: models/oregon/coos/models-by-gers/5e1114e9-f7ae-4182-b6d3-66f4a25dac42.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.22230418
  lat: 43.36310012
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000001f676f0380e5fc0751e15ff77ae454001f676f0380e5fc0e409ce2a7dae454040d9942b3c0e5fc0e409ce2a7dae454040d9942b3c0e5fc0751e15ff77ae454001f676f0380e5fc0751e15ff77ae4540
  bbox:
  - -124.2224225
  - 43.363037
  - -124.2222253
  - 43.3631948
  index_anchor_offset_m: 2.36
---

# 86002905 — Olsson, Captain Bror W., House

631 S. Tenth St., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `5e1114e9-f7ae-4182-b6d3-66f4a25dac42`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002905.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002905 — Olsson, Captain Bror W., House, Coos Bay**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: Bungalow/Craftsman weatherboard low gable wide eaves knee braces, front/rear shed dormers recessed gallery, central recessed porch square posts, hipped bays, concrete base; photo SE
Model: eave 6.2m total 8.8m, rooted in Overture footprint/GERS 5e1114e9-f7ae-4182-b6d3-66f4a25dac42 (280m2), bespoke script pipeline/manual/86002905.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/86002905.py; models/oregon/by-gers/5e1114e9-f7ae-4182-b6d3-66f4a25dac42/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/86002905.py`: recessed central porch square posts + shed dormer gallery + hipped bays.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
