---
nrhp_ref: '91001552'
nrhp_refs_all:
- '91001552'
name: Michos, Thomas, House
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 4400 SW. Scholls Ferry Rd.
gers_id: b8946eac-2a03-477b-b7d8-8694e052a5db
status: finished
publishable: true
held_reason: null
lon: -122.74549903333333
lat: 45.488707425
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001552.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001552.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001552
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
source_script: pipeline/manual/91001552.py
model_file: models/oregon/washington/models-by-gers/b8946eac-2a03-477b-b7d8-8694e052a5db.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.74549903333333
  lat: 45.488707425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000018000000e9e45652b8af5ec0bf4a992f8abe4640853c2762b6af5ec0de4fd72489be46406d5919e8b5af5ec042b3ebde8abe46407f37386cb6af5ec09b125a208bbe4640388b72c4b5af5ec0ed1eea888dbe4640c7a41a51b5af5ec0b2344b5d8dbe4640740580cfb4af5ec05182fe428fbe464045847f11b4af5ec0e1b2afe18ebe4640fd8f02fab3af5ec05254ec1e8fbe4640e6acf47fb3af5ec09e7532dd90be4640c1e7e2cab4af5ec074dcdf8f91be46400278b06ab5af5ec02e0840378fbe46409dc6accdb5af5ec0a5ae6b6a8fbe4640d3aef83cb5af5ec021de848c91be46409762fd55b6af5ec04a157b1e92be4640617ab1e6b6af5ec09329d5f48fbe4640d809d407b7af5ec0c8e0720690be46407874c872b7af5ec070e360808ebe4640bad91f28b7af5ec0dbf5775b8ebe4640e4cbfa83b7af5ec0ca1af5108dbe4640016fdcbdb7af5ec0f9cca32c8dbe464060014c19b8af5ec0a730a5e48bbe4640435e6adfb7af5ec0e2be1fc88bbe4640e9e45652b8af5ec0bf4a992f8abe4640
  bbox:
  - -122.7456251
  - 45.4885603
  - -122.7453308
  - 45.4888342
  index_anchor_offset_m: 0.2
---

# 91001552 — Michos, Thomas, House

4400 SW. Scholls Ferry Rd., Portland, Washington County, Oregon.

Status **finished**. GERS `b8946eac-2a03-477b-b7d8-8694e052a5db`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001552.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001552 — Michos, Thomas, House, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: English Cottage/Elizabethan stucco long gable plan 90x45ft intersecting gabled wings, wood shingle roof, 2 front gable dormers, 3-sided bays, exterior chimney, multi-pane casements; photo aerial+front
Model: eave 5.6m total 8.6m, rooted in Overture footprint/GERS b8946eac-2a03-477b-b7d8-8694e052a5db (287m2), bespoke script pipeline/manual/91001552.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/91001552.py; models/oregon/by-gers/b8946eac-2a03-477b-b7d8-8694e052a5db/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/91001552.py`: intersecting front gabled wings + conical bay roof; stucco/red sash accent.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
