---
nrhp_ref: '100001772'
nrhp_refs_all:
- '100001772'
name: Reed-Cobb-Bowser House and Barn
state: oregon
county: Josephine
county_slug: josephine
city: Merlin
address: 1700 Merlin Rd.
gers_id: 6129151b-3194-43b3-9215-078300ead096
status: finished
publishable: true
held_reason: null
lon: -123.39818145555556
lat: 42.50546167777778
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001772.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001772.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001772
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
source_script: pipeline/manual/100001772.py
model_file: models/oregon/josephine/models-by-gers/6129151b-3194-43b3-9215-078300ead096.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.39818145555556
  lat: 42.50546167777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000003e44fef47ad95ec0e7ccd13eb140454063c4f47379d95ec02d173b2bb3404540506ad4e87ad95ec0b5da68a5b540454085f0c39c7bd95ec068cd8fbfb440454091f7054f7cd95ec04af663eeb5404540ef80a1fd7ed95ec0936c1a80b240454061e3fa777dd95ec0473767e9af404540a95379967bd95ec004842051b24045403e44fef47ad95ec0e7ccd13eb1404540
  bbox:
  - -123.3983759
  - 42.5053684
  - -123.3980379
  - 42.5055521
  index_anchor_offset_m: 2.14
---

# 100001772 — Reed-Cobb-Bowser House and Barn

1700 Merlin Rd., Merlin, Josephine County, Oregon.

Status **finished**. GERS `6129151b-3194-43b3-9215-078300ead096`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001772.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100001772 — Reed-Cobb-Bowser House and Barn, Merlin**

Verdict: publishable
Source: Nomination text read + embedded photos viewed (Photos PDF not digitized)
Evidence: 2.5st Craftsman wood drop/shingle siding, shed+gable full-width front porch columns, flared shingle half-story dentil band brackets, shed/gable dormers, brick chimney; embedded photos (barn separate, Photos PDF not digitized)
Model: eave 6.4m total 9.6m, rooted in Overture footprint/GERS 6129151b-3194-43b3-9215-078300ead096 (284m2), bespoke script pipeline/manual/100001772.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/100001772.py; models/oregon/by-gers/6129151b-3194-43b3-9215-078300ead096/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + embedded photos in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/100001772.py`: full-width front porch columns + flared shingle half-story/dentil band + shed dormer.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
