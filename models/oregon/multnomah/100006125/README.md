---
nrhp_ref: '100006125'
nrhp_refs_all:
- '100006125'
name: Patton Home
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4619 North Michigan Ave.
gers_id: f569621c-3d49-418b-83b9-0cd6f8af551f
status: finished
publishable: true
held_reason: null
lon: -122.67753390869565
lat: 45.55641705652174
eave_height_m: 8.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006125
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
source_script: pipeline/manual/100006125.py
model_file: models/oregon/multnomah/models-by-gers/f569621c-3d49-418b-83b9-0cd6f8af551f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67753390869565
  lat: 45.55641705652174
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001700000001f73c7f5aab5ec0c3a0a75c3cc7464078584d7c5aab5ec069215c5c3ec7464083fa96395dab5ec0a5dde8633ec74640e219d93a5dab5ec0f8c7d68e3dc746409824856863ab5ec099bf9d9f3dc7464015a28d6d63ab5ec00c2bcbc639c746403618343e5dab5ec06b3304b639c746403618343e5dab5ec002ff4a9d36c7464020da7d7d63ab5ec01a41199936c7464020da7d7d63ab5ec0c868d3c732c74640fa168c005dab5ec028710cb732c74640d097defe5cab5ec03f7f901b34c74640782403e55bab5ec0eb80351834c74640d74345e65bab5ec087d569ee32c74640202a8d9859ab5ec0e0d8b3e732c746406d0cf09359ab5ec07ff21c3636c7464090df36ae5aab5ec03e31a13836c7464013622ea95aab5ec030a589d239c7464002840f255aab5ec0246d99c239c746406dc438245aab5ec09a8356163bc74640dead2cd159ab5ec0d03af4273bc74640b42e7fcf59ab5ec09a21fa5a3cc7464001f73c7f5aab5ec0c3a0a75c3cc74640
  bbox:
  - -122.6779474
  - 45.5562352
  - -122.6773424
  - 45.5565915
  index_anchor_offset_m: 4.0
---

# 100006125 — Patton Home

4619 North Michigan Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f569621c-3d49-418b-83b9-0cd6f8af551f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006125.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100006125 — Patton Home, Portland**

Verdict: publishable
Source: Substitute nomination via Oregon SHPO Heritage Data / web copy, labelled in metadata (NPS PDF returned placeholder, not digitized); text read + photos viewed in substitute
Evidence: SUBSTITUTE OR-SHPO: multi-wing 2.5st brick/stucco Colonial/Tudor/Flemish/Jacobean wings 1894-1926, cross gables composition roof, classical column porch E, quoins Palladian windows; photos E/N/W
Model: eave 8.6m total 12.0m, rooted in Overture footprint/GERS f569621c-3d49-418b-83b9-0cd6f8af551f (1320m2), bespoke script pipeline/manual/100006125.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/100006125.py; models/oregon/by-gers/f569621c-3d49-418b-83b9-0cd6f8af551f/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: substitute OR-SHPO nomination PDF in cache (Section 7 + photos) + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/100006125.py`: cross-gable front + classical-column porch + Palladian grouping (substitute S7 multi-wing).
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
