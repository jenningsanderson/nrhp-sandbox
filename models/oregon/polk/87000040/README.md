---
nrhp_ref: '87000040'
nrhp_refs_all:
- '87000040'
name: Saint Patrick's Roman Catholic Church
state: oregon
county: Polk
county_slug: polk
city: Independence
address: 330 Monmouth St.
gers_id: ec0fb0b0-30ff-4633-b644-1f01ed58a51e
status: finished
publishable: true
held_reason: null
lon: -123.18785384444443
lat: 44.85134658888889
eave_height_m: 5.0
total_height_m: 15.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000040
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
source_script: pipeline/manual/87000040.py
model_file: models/oregon/polk/models-by-gers/ec0fb0b0-30ff-4633-b644-1f01ed58a51e.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.18785384444443
  lat: 44.85134658888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000006e75ef9705cc5ec05e3b0785f76c4640346612f502cc5ec01070ad9bf76c4640b7ff120203cc5ec04af2b798fa6c464056478e7406cc5ec0f1c05b7bfa6c464074a5547806cc5ec097d17e5afb6c46407f1c284b08cc5ec08b998e4afb6c4640ea45483808cc5ec04c46dfeef66c46407a96d69505cc5ec0ff7a8505f76c46406e75ef9705cc5ec05e3b0785f76c4640
  bbox:
  - -123.1880062
  - 44.8512858
  - -123.1876805
  - 44.8514207
  index_anchor_offset_m: 0.95
---

# 87000040 — Saint Patrick's Roman Catholic Church

330 Monmouth St., Independence, Polk County, Oregon.

Status **finished**. GERS `ec0fb0b0-30ff-4633-b644-1f01ed58a51e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000040.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 3.47 contradicted by photos/text (original steeple 50ft); heights estimated from photo proportions
- Transept/quarters roof intersections simplified where they merge into nave roof

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000040 Saint Patrick's Roman Catholic Church — REVIEW**

Status: **publishable**

Evidence: Nomination text read, photos viewed (8pp). 1874/1910 Georgian remodel, shiplap, elongated nave + gabled transept + west bungalow quarters, 3 arched Cathedral-glass bays/side, square 4-section east tower, octagonal belfry, bell dome + cross, south porch, brick chimneys. Footprint 25.7x14.9m rooted as-is; Overture height 3.47m contradicted, rejected.

Iteration: Render1 tower dome/cross too small, transept gable poked through nave roof; render2 taller dome/cross, transept lowered/narrowed. Render2 vs east/south photos: white church, steep dark roof, dominant tower reads correctly.

Gaps: Heights from photo proportions; transept/quarters roof intersections simplified.

Script: `pipeline/manual/87000040.py` · Renders: render1, render2

### Independent review (iteration 3, reviewer did not sculpt) — verdict: publishable (held=false preserved)

Read cached nomination Text; viewed nomination Photos (pdftoppm, east/south/west/north); viewed render2, script, metadata.

Fixes: Belfry was squat with barely-visible openings under an oversize cone and a speck cross vs photos' tall octagonal belfry, large arched openings, small bell dome + Latin cross: belfry raised 11.65->12.35m, openings enlarged/darkened, dome radius 2.05->1.80m, cross enlarged/darkened (total 15.45m); furnace chimney reduced. Render3 viewed: cross/belfry/dome now read at photo scale.

Remaining: Heights photo-proportioned; transept/quarters roof intersections simplified; quarters porch slab simplified.

Renders: render1, render2, render3 (painter-sort artifacts in PNG are render-only; glTF double-sided). Metadata iterations=3 with `independentReview`.
