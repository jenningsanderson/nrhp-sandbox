---
nrhp_ref: '02000670'
nrhp_refs_all:
- '02000670'
name: Portland Railway, Light and Power Sellwood Division Carbarn Office and Clubhouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 8825 SE. 11th Ave.
gers_id: c04e73a3-78a5-4633-94ed-3c22454143ee
status: finished
publishable: true
held_reason: null
lon: -122.65525436923076
lat: 45.458892869230766
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000670.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000670.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000670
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
source_script: pipeline/manual/02000670.py
model_file: models/oregon/multnomah/models-by-gers/c04e73a3-78a5-4633-94ed-3c22454143ee.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65525436923076
  lat: 45.458892869230766
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000aa115553eda95ec0bde0d39cbcba4640ecd2d050eda95ec0f8f24c79beba4640bcd5ce8beea95ec010351b75beba46409e770888eea95ec07bff7ae0beba4640123a9e85f3a95ec00fbf51e1beba4640b31a5c84f3a95ec02997c62fbcba464031cf4a5af1a95ec01155f833bcba46403df03158f1a95ec047825fd9bbba46405bb05417f0a95ec05ec42dd5bbba4640508f6d19f0a95ec0f9122a38bcba46401bde077beea95ec064535337bcba4640445db57ceea95ec06ae27899bcba4640aa115553eda95ec0bde0d39cbcba4640
  bbox:
  - -122.6554884
  - 45.4588572
  - -122.6551096
  - 45.4589502
  index_anchor_offset_m: 3.93
---

# 02000670 — Portland Railway, Light and Power Sellwood Division Carbarn Office and Clubhouse

8825 SE. 11th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c04e73a3-78a5-4633-94ed-3c22454143ee`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000670.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000670 — Portland Railway, Light and Power Sellwood Division Carbarn Office and Clubhouse, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2st red brick rectilinear 30x76ft concrete/stucco basement, 4 sections recessed panels cast lintels belt course metal cornice, 11 openings/level N; photo rail elevation
Model: eave 7.6m total 8.4m, rooted in Overture footprint/GERS c04e73a3-78a5-4633-94ed-3c22454143ee (260m2), bespoke script pipeline/manual/02000670.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/02000670.py; models/oregon/by-gers/c04e73a3-78a5-4633-94ed-3c22454143ee/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/02000670.py`: parapet deck cap + belt courses/recessed-panel bands + small SW chimney.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
