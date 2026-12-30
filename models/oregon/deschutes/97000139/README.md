---
nrhp_ref: '97000139'
nrhp_refs_all:
- '97000139'
name: Odem, Milton, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Redmond
address: 623 S. W. 12th St.
gers_id: 9128fbaa-6199-449f-86f6-a3f55d9eecc4
status: finished
publishable: true
held_reason: null
lon: -121.1809777
lat: 44.27114824
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000139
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
source_script: pipeline/manual/97000139.py
model_file: models/oregon/deschutes/models-by-gers/9128fbaa-6199-449f-86f6-a3f55d9eecc4.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.1809777
  lat: 44.27114824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000061f25025944b5ec05b615518b62246405a12a0a6964b5ec038e7960cb622464048d5c0a0964b5ec08143a852b32246404fb5711f944b5ec00ffe8f5db322464061f25025944b5ec05b615518b6224640
  bbox:
  - -121.18107
  - 44.2710975
  - -121.1809157
  - 44.2711821
  index_anchor_offset_m: 1.52
---

# 97000139 — Odem, Milton, House

623 S. W. 12th St., Redmond, Deschutes County, Oregon.

Status **finished**. GERS `9128fbaa-6199-449f-86f6-a3f55d9eecc4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000139.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000139 — Odem, Milton, House, Redmond**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 1st Streamlined Moderne 26x33ft spatter-dash stucco flat roof straight/stepped parapet, horizontal graduated bands, corner-turning window, asymmetrical facade; photo main facade
Model: eave 3.6m total 4.3m, rooted in Overture footprint/GERS 9128fbaa-6199-449f-86f6-a3f55d9eecc4 (113m2), bespoke script pipeline/manual/97000139.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/97000139.py; models/oregon/by-gers/9128fbaa-6199-449f-86f6-a3f55d9eecc4/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/97000139.py`: parapet deck cap + graduated horizontal bands + corner window (S7 Streamlined Moderne).
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
