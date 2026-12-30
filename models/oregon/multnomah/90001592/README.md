---
nrhp_ref: '90001592'
nrhp_refs_all:
- '90001592'
name: Morgan, Melinda E., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3115 NW. Thurman St.
gers_id: 2d887407-7605-4e6a-a132-48d431b0fe71
status: finished
publishable: true
held_reason: null
lon: -122.71404811538461
lat: 45.53599628461538
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001592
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
source_script: pipeline/manual/90001592.py
model_file: models/oregon/multnomah/models-by-gers/2d887407-7605-4e6a-a132-48d431b0fe71.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71404811538461
  lat: 45.53599628461538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000d0000005eb818a8b1ad5ec0520141ca99c44640eca012d7b1ad5ec057b840dd9bc446400b308738b1ad5ec09eacbdf49bc446408dc98745b1ad5ec091de26929ec446409854c8f0b3ad5ec0203dea549ec446406ed51aefb3ad5ec032f092ee9dc4464074c06499b4ad5ec0563c3fd69dc446400f9c33a2b4ad5ec0758f6cae9ac44640d36c7940b4ad5ec05e4d9eb29ac4464062105839b4ad5ec05e81e84999c4464051d9b0a6b2ad5ec00bb19f6a99c44640b1f8f2a7b2ad5ec0b70e69af99c446405eb818a8b1ad5ec0520141ca99c44640
  bbox:
  - -122.71415
  - 45.535928
  - -122.7139417
  - 45.5360892
  index_anchor_offset_m: 1.4
---

# 90001592 — Morgan, Melinda E., House

3115 NW. Thurman St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2d887407-7605-4e6a-a132-48d431b0fe71`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001592.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001592 — Morgan, Melinda E., House, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2.5st Colonial Revival/Queen Anne weatherboard steep hip hipped dormers, asymmetrical facade, 2st polygonal W bay, Tuscan porch columns, corbelled chimney; photo front
Model: eave 7.4m total 11.2m, rooted in Overture footprint/GERS 2d887407-7605-4e6a-a132-48d431b0fe71 (237m2), bespoke script pipeline/manual/90001592.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/90001592.py; models/oregon/by-gers/2d887407-7605-4e6a-a132-48d431b0fe71/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/90001592.py`: Tuscan-column porch, 2st polygonal bay, tall corbelled chimney.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
