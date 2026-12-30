---
nrhp_ref: '85003081'
nrhp_refs_all:
- '85003081'
name: Reinhart, Jacques and Amelia, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 7821 S.E. Thirtieth Ave.
gers_id: 0bc48eea-6378-4dea-b640-0e951cbb559c
status: finished
publishable: true
held_reason: null
lon: -122.63274138
lat: 45.4676759
eave_height_m: 7.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003081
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
source_script: pipeline/manual/85003081.py
model_file: models/oregon/multnomah/models-by-gers/0bc48eea-6378-4dea-b640-0e951cbb559c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63274138
  lat: 45.4676759
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000771cf5c67fa85ec01741086ddebb4640cb1a50ca7fa85ec03d85b762dabb46407209d16b7da85ec055c7855edabb46401f0b76687da85ec0c442ad69debb4640771cf5c67fa85ec01741086ddebb4640
  bbox:
  - -122.6327997
  - 45.4676016
  - -122.6326543
  - 45.4677254
  index_anchor_offset_m: 1.77
---

# 85003081 — Reinhart, Jacques and Amelia, House

7821 S.E. Thirtieth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0bc48eea-6378-4dea-b640-0e951cbb559c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003081.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003081 — Reinhart, Jacques and Amelia, House, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2.5st Colonial Revival 47x30ft stucco/weatherboard steep Georgian hip, 3-bay facade Tuscan cluster portico Palladian window, wide pedimented dormer, E bays; photo E facade/interior
Model: eave 7.8m total 11.2m, rooted in Overture footprint/GERS 0bc48eea-6378-4dea-b640-0e951cbb559c (155m2), bespoke script pipeline/manual/85003081.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/85003081.py; models/oregon/by-gers/0bc48eea-6378-4dea-b640-0e951cbb559c/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/85003081.py`: Tuscan cluster portico w/ upper deck + wide pedimented dormer + Palladian window.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
