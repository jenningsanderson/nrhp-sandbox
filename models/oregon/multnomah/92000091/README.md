---
nrhp_ref: '92000091'
nrhp_refs_all:
- '92000091'
name: Pacific Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 520 SW. Yamhill St.
gers_id: 9e81a41d-074d-40f7-a1ef-f1fc839ce9c1
status: finished
publishable: true
held_reason: null
lon: -122.67853963333334
lat: 45.518136633333334
eave_height_m: 31.0
total_height_m: 35.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000091.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000091.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000091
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
source_script: pipeline/manual/92000091.py
model_file: models/oregon/multnomah/models-by-gers/9e81a41d-074d-40f7-a1ef-f1fc839ce9c1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67853963333334
  lat: 45.518136633333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000b119e0826cab5ec0c364aa6054c246403ca5deae72ab5ec0bb815da857c246400028356a74ab5ec07172bf4351c24640b9e8bf6268ab5ec092a34ade4ac24640f56569a766ab5ec0dcb2e84251c24640b119e0826cab5ec0c364aa6054c24640
  bbox:
  - -122.6789804
  - 45.5179098
  - -122.6781405
  - 45.5183001
  index_anchor_offset_m: 3.86
---

# 92000091 — Pacific Building

520 SW. Yamhill St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9e81a41d-074d-40f7-a1ef-f1fc839ce9c1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000091.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000091 — Pacific Building, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 10st Italian Renaissance beige brick/terra cotta 200ft, rusticated 2st base central 28ft arch, plain brick shaft steel casements, 6ft cornice, low hip red mission tile shed dormers; photo N/E
Model: eave 31.0m total 35.5m, rooted in Overture footprint/GERS 9e81a41d-074d-40f7-a1ef-f1fc839ce9c1 (1422m2), bespoke script pipeline/manual/92000091.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/92000091.py; models/oregon/by-gers/9e81a41d-074d-40f7-a1ef-f1fc839ce9c1/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/92000091.py`: low-pitched mission-tile hip: roof colour/tile band + shed dormers + rusticated base/arch entry.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
