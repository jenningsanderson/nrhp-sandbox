---
nrhp_ref: '74001715'
nrhp_refs_all:
- '74001715'
name: Watzek, Aubrey R., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1061 SW Skyline Blvd.
gers_id: de187af9-f220-4027-8aef-2d40211ebac3
status: finished
publishable: true
held_reason: null
lon: -122.7282044
lat: 45.5151905
eave_height_m: 3.15
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001715
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001715.py
model_file: models/oregon/multnomah/models-by-gers/de187af9-f220-4027-8aef-2d40211ebac3.gltf
index: models/oregon/multnomah/index.yaml
---

# 74001715 — Watzek, Aubrey R., House

1061 SW Skyline Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `de187af9-f220-4027-8aef-2d40211ebac3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001715.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint includes garden/court walls; wings composed around courtyard hole in envelope, exact wing partitions inferred from hole+photos
- Render1: courtyard/pool invisible, read as one bar - view azimuth changed into court, roof lightened, pool/glazing saturated

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001715 Watzek, Aubrey R., House — REVIEW**

Status: **publishable**

Evidence: Text+Photos read/viewed. Yeon 1937 single-story wood wings, gables, blank street wall, courtyard+reflecting pool, window walls/posts, brick chimney. Wings composed around footprint courtyard hole.

Iteration (render1 -> render2, vs photo): Render1 read as one bar, court invisible; changed azimuth into court, lightened roof, saturated glazing/pool.

Gaps/held: Footprint includes garden walls; wing partitions inferred from hole+photos.

Script: `pipeline/manual/74001715.py` · Renders: render1, render2

### Independent review (render3, 2026-12-27)

Reviewer did not sculpt the original. Cache nomination text read and
photos viewed (substitute sources labelled where NPS not digitized);
render2 compared against photos.

Largest defect: Reflecting pool/courtyard invisible, roof slabs overhung court, glazing oversaturated.

Fix: Raised/enlarged pool rim+water on court paving, reduced roof overhang/ridge, desaturated glazing, AZ140->225 into courtyard. Reran `python3 pipeline/manual/74001715.py 3` -> render3,
viewed render3. Metadata iterations=3 with `independentReview` record.

Verdict: **publishable**.
