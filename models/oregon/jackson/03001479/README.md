---
nrhp_ref: 03001479
nrhp_refs_all:
- 03001479
name: Mountain House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 1148 Old Highway 99 South
gers_id: c54567f9-2bad-4bee-80f7-6e11f4990468
status: finished
publishable: true
held_reason: null
lon: -122.60947228888888
lat: 42.12567201111111
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001479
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
source_script: pipeline/manual/03001479.py
model_file: models/oregon/jackson/models-by-gers/c54567f9-2bad-4bee-80f7-6e11f4990468.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.60947228888888
  lat: 42.12567201111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000b7eba52902a75ec0c44f2d6c171045409399c1ce03a75ec0782ee7ad151045405e2d776602a75ec04ae4ccc012104540a6cb07a900a75ec007793d98141045402ff7c95100a75ec073d30be31310454048c9062dffa65ec0fbf89518151045405385f53501a75ec0649de0511910454082a7357202a75ec0d644550218104540b7eba52902a75ec0c44f2d6c17104540
  bbox:
  - -122.6096074
  - 42.1255723
  - -122.6093247
  - 42.1257727
  index_anchor_offset_m: 1.97
---

# 03001479 — Mountain House

1148 Old Highway 99 South, Ashland, Jackson County, Oregon.

Status **finished**. GERS `c54567f9-2bad-4bee-80f7-6e11f4990468`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001479.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03001479 — Mountain House, Ashland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 1852 1.5st saltbox/gabled weatherboard +1887 2st front volume 38x24ft, full-width 8ft porch wraps E, brown asphalt shingle, square 6-light upper windows; photo front porch
Model: eave 6.4m total 8.8m, rooted in Overture footprint/GERS c54567f9-2bad-4bee-80f7-6e11f4990468 (257m2), bespoke script pipeline/manual/03001479.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/03001479.py; models/oregon/by-gers/c54567f9-2bad-4bee-80f7-6e11f4990468/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/03001479.py`: full-width front porch w/ posts (photo) on 1887 volume.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
