---
nrhp_ref: '86002911'
nrhp_refs_all:
- '86002911'
name: Prince, Thomas, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2903 N.E. Alameda St.
gers_id: 79660a49-c344-4619-8614-ac8e86c98bd1
status: finished
publishable: true
held_reason: null
lon: -122.63561030000001
lat: 45.550483220000004
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002911.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002911.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002911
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
source_script: pipeline/manual/86002911.py
model_file: models/oregon/multnomah/models-by-gers/79660a49-c344-4619-8614-ac8e86c98bd1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63561030000001
  lat: 45.550483220000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000724f5777aca85ec052aa8e6676c6464035e61a0bafa85ec034b9bd4978c64640f3380ce6afa85ec07c9f05fc75c6464030a24852ada85ec09b90d61874c64640724f5777aca85ec052aa8e6676c64640
  bbox:
  - -122.635736
  - 45.550418
  - -122.6355265
  - 45.5505459
  index_anchor_offset_m: 1.64
---

# 86002911 — Prince, Thomas, House

2903 N.E. Alameda St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `79660a49-c344-4619-8614-ac8e86c98bd1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002911.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002911 — Prince, Thomas, House, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 3st Georgian brick slate roof dentil cornice, S gable wings hip centre, balconied Doric portico W wing, polygonal bay balcony, pedimented dormers, massive W chimney; photo S
Model: eave 9.6m total 13.2m, rooted in Overture footprint/GERS 79660a49-c344-4619-8614-ac8e86c98bd1 (122m2), bespoke script pipeline/manual/86002911.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/86002911.py; models/oregon/by-gers/79660a49-c344-4619-8614-ac8e86c98bd1/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/86002911.py`: balconied Doric portico + pedimented dormers + dentil cornice band (slate roof).
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
