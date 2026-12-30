---
nrhp_ref: '82003720'
nrhp_refs_all:
- '82003720'
name: Pernot, Dr. Henry S., House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 242 SW 5th St.
gers_id: 8addab0c-8913-4583-ba63-bb9f2b6ddf6d
status: finished
publishable: true
held_reason: null
lon: -123.26420472
lat: 44.56324570666666
eave_height_m: 8.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003720.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003720.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003720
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
source_script: pipeline/manual/82003720.py
model_file: models/oregon/benton/models-by-gers/8addab0c-8913-4583-ba63-bb9f2b6ddf6d.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26420472
  lat: 44.56324570666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f00000054991881e7d05ec03b0ac6771848464036c588e9e7d05ec005af4cae18484640e3981bc2e7d05ec0ff61a648194846406b1d6679e8d05ec046b247a8194846403c99c981e8d05ec09a82908719484640e24a2cdfe9d05ec0c3e7983d1a484640dc453de9e9d05ec0057b02171a48464005c24eb1ead05ec01c47077f1a484640ed65db69ebd05ec01eaf9bad1748464089a93ea1e8d05ec024e8d43a1648464053db977de8d05ec012633ec51648464054967c47e8d05ec0e3b08fa9164846401ec8d523e8d05ec0faaaa635174846407d8bf3dce7d05ec065bdbd101748464054991881e7d05ec03b0ac67718484640
  bbox:
  - -123.2643685
  - 44.5631784
  - -123.2641299
  - 44.5633086
  index_anchor_offset_m: 3.74
---

# 82003720 — Pernot, Dr. Henry S., House

242 SW 5th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `8addab0c-8913-4583-ba63-bb9f2b6ddf6d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003720.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003720 — Pernot, Dr. Henry S., House, Corvallis**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2.5st Queen Anne/Stick 51x35ft wood, hip+cross gables cedar shake, decorative stickwork, 5 small front porches turned posts, polygonal bay, imbricated gables; photo E/S
Model: eave 8.0m total 11.6m, rooted in Overture footprint/GERS 8addab0c-8913-4583-ba63-bb9f2b6ddf6d (169m2), bespoke script pipeline/manual/82003720.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/82003720.py; models/oregon/by-gers/8addab0c-8913-4583-ba63-bb9f2b6ddf6d/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/82003720.py`: pale-yellow/white trim (S7) + five-porch front rhythm (2 shown) + stickwork bands.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
