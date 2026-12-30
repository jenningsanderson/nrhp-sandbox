---
nrhp_ref: '78002306'
nrhp_refs_all:
- '78002306'
name: Bank of California Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 330 SW 6th Ave.
gers_id: ed50c5a2-11b2-4b6b-8f72-1b3bab8802d5
status: finished
publishable: true
held_reason: null
lon: -122.67723086000001
lat: 45.52119716
eave_height_m: 13.15
total_height_m: 15.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002306
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002306.py
model_file: models/oregon/multnomah/models-by-gers/ed50c5a2-11b2-4b6b-8f72-1b3bab8802d5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67723086000001
  lat: 45.52119716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d2ba57f759ab5ec0a4479dcab3c24640aa3011ca56ab5ec07ba01518b2c246407c9e3f6d54ab5ec0534abec8bac24640a428869a57ab5ec07cf1457bbcc24640d2ba57f759ab5ec0a4479dcab3c24640
  bbox:
  - -122.6773661
  - 45.52106
  - -122.677028
  - 45.521377
  index_anchor_offset_m: 3.54
---

# 78002306 — Bank of California Building

330 SW 6th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `ed50c5a2-11b2-4b6b-8f72-1b3bab8802d5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002306.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Render1: east blind panels bled through, brackets dotty, roof too red - blank party wall, larger brackets, muted/lowered tile hip. South arch count 3 from corner photo (text specifies west 5 only); east blind arches inferred from text party/blind-arch description
- Overture heightM 20.8/floors2 inconsistent with text dimensions+photos - not adopted

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002306 Bank of California Building — REVIEW**

Status: **publishable**

Evidence: Text+Photos cache read/viewed. Palazzo rusticated terra-cotta, west 5 tall arches+small rect above, frieze/bracketed cornice, tile hip, bronze portico centre arch, north small windows.

Iteration (render1 -> render2, vs photo): Render1 blind panels bled through, brackets dotty, roof too red -> blank party wall, larger brackets, muted/lowered hip. Render2 vs W+N photo: 5-arch west facade + cornice + hip read.

Gaps/held: South arch count from photo; Overture 20.8m rejected vs text 28/35ft dimensions.

Script: `pipeline/manual/78002306.py` · Renders: render1, render2

### Independent review — iteration 3
Reviewer did not sculpt. Read cache Text, viewed Photos and render2, fixed largest discrepancies in `pipeline/manual/78002306.py`, reran argument `3`, viewed render3.
Status: **publishable** (held preserved: False)
Fixes: North wall corrected to arched openings + small rect above (text: plaster rusticated simulating W/S; photo N+W) instead of small-rect tiers; true arched heads (trim+glass fans), transoms and centre mullions on W/S/N arches; projecting cornice cap under hip eave.
Remaining: South arch count 3 from photo; east party wall blank; Overture 20.8m rejected vs text 28/35ft.
Renders: render1, render2, render3
