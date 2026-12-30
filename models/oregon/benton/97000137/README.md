---
nrhp_ref: '97000137'
nrhp_refs_all:
- '97000137'
name: Willamette Valley and Coast Railroad Depot-- Corvallis
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 500 S. W. 7th St.
gers_id: e41093c5-873c-44f1-b3c5-32946330eeba
status: finished
publishable: true
held_reason: null
lon: -123.2675701
lat: 44.5614101
eave_height_m: 6.1
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000137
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
source_script: pipeline/manual/97000137.py
model_file: models/oregon/benton/models-by-gers/e41093c5-873c-44f1-b3c5-32946330eeba.gltf
index: models/oregon/benton/index.yaml
---

# 97000137 — Willamette Valley and Coast Railroad Depot-- Corvallis

500 S. W. 7th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `e41093c5-873c-44f1-b3c5-32946330eeba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000137.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Siding colour inferred from B&W photos; scrolled rafter tails/brackets simplified; heights estimated; independent review removed invented S freight windows, added S freight doors/canopy/brick chimneys, 3N+1S depot doors
- Render1/2 iteration in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000137 Willamette Valley & Coast Railroad Depot, Corvallis — PUBLISHABLE**

### Evidence
Substitute historic-structures.com detailed description (cache absent, NPS not fetched, NOT photo-reviewed): east 35ft 2-story front-gabled Stick/Swiss-Chalet depot, west 60'8in 1-story freight wing, 40'3in wide, wide overhangs, stick band, picket gable trim, N porch, S loading platform, freight doors. Footprint ~31x13.5m vs documented 29.2x12.3m+platform.

### Iterations (render1 viewed, fixed, render2 viewed)
Render1 east gable blank -> added east windows/door both floors. Render2 two-volume massing, perpendicular depot ridge vs parallel wing ridge, platform/porch read correctly.

### Gaps
Siding colour inferred; scrolled rafter tails simplified; heights estimated; Overture heightM 4.49 contradicted by 2-story volume.

Script: pipeline/manual/97000137.py; renders render1 / render2. No manifest/progress edits.

### Independent review (render3)
PUBLISHABLE. Nomination Text+Photos read/viewed. Fixes: invented 5 south freight windows removed -> 2 south freight doors (3N/2S/1W, NO freight windows), extended south canopy over loading platform added, two brick chimneys (exterior S gable + interior) replacing single cream chimney, depot doors 3N+1S. Render3 viewed: two-volume massing, perpendicular/parallel ridges, canopy/platform/freight doors read. Footprint ~31x13.5m vs 29.2x12.3m+platform.
