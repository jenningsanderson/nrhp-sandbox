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
lon: -122.71123626129032
lat: 45.53402645483871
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
anchor:
  lon: -122.71123626129032
  lat: 45.53402645483871
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000001f0000008c01c8bf85ad5ec036bfab2f5cc446409822afbd85ad5ec006216aec5cc44640cd04c3b986ad5ec0776682e15cc446407a0668b686ad5ec0b33cb4345cc44640f1ac93e986ad5ec0e3c0502c5cc44640680ea4e686ad5ec0ef12e6875bc446406dcbdb6c87ad5ec0a2197a7a5bc44640ea31db5f87ad5ec0fce07cea58c446403229f4b086ad5ec0de99bff858c446403e4adbae86ad5ec0cdd2a98658c44640b1c975ae83ad5ec08b112e8958c44640a5a88eb083ad5ec008196dfa58c4464010035dfb82ad5ec044d5f90159c44640b1e31afa82ad5ec0c0dc387359c44640b7baf7cb82ad5ec01465cae259c4464099733ada82ad5ec013c1ee2a5ac4464004e275fd82ad5ec03164d0645ac4464099a14cfe82ad5ec013a749df5ac44640abad7da683ad5ec0e9279cdd5ac44640d42c2ba883ad5ec0ae2358665bc44640bc4681f483ad5ec02ba1606b5bc44640ceb1721e84ad5ec0ef40f8ab5bc446400480194284ad5ec072f101cb5bc44640812b346b84ad5ec0e9691bda5bc44640fed64e9484ad5ec0bfea6dd85bc44640d485b3b684ad5ec0b9b76cbe5bc44640aa3418d984ad5ec0e308089c5bc44640b06719f384ad5ec0f5e9c2595bc446408ca5a37785ad5ec0e3ace3535bc4464092c19b7f85ad5ec0f5fd2f325cc446408c01c8bf85ad5ec036bfab2f5cc44640
  bbox:
  - -122.7113907
  - 45.5339516
  - -122.7111082
  - 45.5340858
  index_anchor_offset_m: 1.87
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
