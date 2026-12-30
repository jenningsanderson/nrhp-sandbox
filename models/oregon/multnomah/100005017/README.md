---
nrhp_ref: '100005017'
nrhp_refs_all:
- '100005017'
name: Miller, Elmer and Linnie, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 89 NE Thompson St.
gers_id: 549c3934-ad99-4377-a1e9-c5f603c48531
status: finished
publishable: true
held_reason: null
lon: -122.66435218571428
lat: 45.539174714285714
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005017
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
source_script: pipeline/manual/100005017.py
model_file: models/oregon/multnomah/models-by-gers/549c3934-ad99-4377-a1e9-c5f603c48531.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66435218571428
  lat: 45.539174714285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000045fc790984aa5ec034c5d27602c54640f2fd1e0684aa5ec0562de92807c546403e6480fa85aa5ec0146c6d2b07c546405cc246fe85aa5ec0f97e0f0302c546403377e39384aa5ec03b408b0002c546406917789384aa5ec0c984a97702c5464045fc790984aa5ec034c5d27602c54640
  bbox:
  - -122.6644283
  - 45.5391236
  - -122.6643081
  - 45.5392813
  index_anchor_offset_m: 4.03
---

# 100005017 — Miller, Elmer and Linnie, House

89 NE Thompson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `549c3934-ad99-4377-a1e9-c5f603c48531`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005017.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005017 — Miller, Elmer and Linnie, House, Portland**

Verdict: publishable
Source: Substitute nomination via Oregon SHPO Heritage Data / web copy, labelled in metadata (NPS PDF returned placeholder, not digitized); text read + photos viewed in substitute
Evidence: SUBSTITUTE OR-SHPO nomination (NPS PDF not digitized): 2.5st Queen Anne wood/drop siding steep hip, octagonal SE turret steep spire, gabled dormers over polygonal bays, wrap porch Doric columns, brick chimney; photos S/E
Model: eave 7.4m total 11.0m, rooted in Overture footprint/GERS 549c3934-ad99-4377-a1e9-c5f603c48531 (159m2), bespoke script pipeline/manual/100005017.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/100005017.py; models/oregon/by-gers/549c3934-ad99-4377-a1e9-c5f603c48531/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: substitute OR-SHPO nomination PDF in cache (Section 7 + photos) + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/100005017.py`: octagonal SE turret w/ steep spire + wrap porch; wall colour off saturated yellow to pale siding.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
