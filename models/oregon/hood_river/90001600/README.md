---
nrhp_ref: '90001600'
nrhp_refs_all:
- '90001600'
name: Murphy, Lester and Hazel, House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 1006 Sherman St.
gers_id: a4104f25-382f-4878-a2d0-319d5bebda53
status: finished
publishable: true
held_reason: null
lon: -121.5217638
lat: 45.7073448
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001600.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001600.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001600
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
source_script: pipeline/manual/90001600.py
model_file: models/oregon/hood_river/models-by-gers/a4104f25-382f-4878-a2d0-319d5bebda53.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.5217638
  lat: 45.7073448
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d8f335cb65615ec077f4bf5c8bda46400778d2c265615ec049d8b79388da46400fb743c362615ec0eacf7ea488da4640f77475c762615ec018ec866d8bda4640d8f335cb65615ec077f4bf5c8bda4640
  bbox:
  - -121.521838
  - 45.707293
  - -121.521653
  - 45.70738
  index_anchor_offset_m: 1.71
---

# 90001600 — Murphy, Lester and Hazel, House

1006 Sherman St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `a4104f25-382f-4878-a2d0-319d5bebda53`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001600.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001600 — Murphy, Lester and Hazel, House, Hood River**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 1.5st Dutch Colonial 34x46ft weatherboard gambrel eave returns, continuous shed dormers, fanlights gambrel ends, central Tuscan portico broken pediment, end brick chimney, 6/1 sash; photo S front
Model: eave 4.6m total 8.4m, rooted in Overture footprint/GERS a4104f25-382f-4878-a2d0-319d5bebda53 (135m2), bespoke script pipeline/manual/90001600.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/90001600.py; models/oregon/by-gers/a4104f25-382f-4878-a2d0-319d5bebda53/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/90001600.py`: continuous shed dormer band + broken-pediment Tuscan portico; gambrel eave band.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
