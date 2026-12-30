---
nrhp_ref: '77001115'
nrhp_refs_all:
- '77001115'
name: Eaton, Abel E., House
state: oregon
county: Union
county_slug: union
city: Union
address: 464 N. Main St.
gers_id: 9e596991-7acf-44eb-83a6-975d71ee7a2a
status: finished
publishable: true
held_reason: null
lon: -117.86582924583332
lat: 45.21172715833333
eave_height_m: 3.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001115
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/77001115.py
model_file: models/oregon/union/models-by-gers/9e596991-7acf-44eb-83a6-975d71ee7a2a.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -117.86582924583332
  lat: 45.21172715833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000018000000e27e767668775dc0f3cd91f0189b46409b2ed51668775dc0ff058200199b46403c269c2768775dc08de843bc1a9b46403638b64368775dc004bd81131b9b4640e27e767668775dc0e6d1e8691b9b4640c465cba868775dc0cebd2c921b9b464071ac8bdb68775dc0daf51ca21b9b46406b31d35169775dc0daf51ca21b9b464077aede9769775dc0c870862c1c9b4640dbb86a436a775dc0e0b254281c9b464088ff2a766a775dc0e62d0db21b9b464011b287516b775dc0daf51ca21b9b46405273034f6b775dc034411e0b1b9b46408de7d8e66b775dc0f88491031b9b4640521443cd6b775dc035a9b239189b46405273034f6b775dc01d67e43d189b46405273034f6b775dc09a88c8fa179b4640d53db2b96a775dc08346fafe179b46402fe5d76a6a775dc024b48aa3179b46404d8b55de69775dc00c72bca7179b464077aede9769775dc0fabe130e189b4640fa4a7bde68775dc006f7031e189b4640d141977068775dc0940d1071189b4640e27e767668775dc0f3cd91f0189b4640
  bbox:
  - -117.8659608
  - 45.2116589
  - -117.8657281
  - 45.2117973
  index_anchor_offset_m: 1.17
---

# 77001115 — Eaton, Abel E., House

464 N. Main St., Union, Union County, Oregon.

Status **finished**. GERS `9e596991-7acf-44eb-83a6-975d71ee7a2a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001115.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001115 — Eaton, Abel E., House (Union)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Second Empire c1893, 1.5st brick, bell-cast mansard half-story Palladian E/S round-head N/W, 2.5st mansard tower NE belvedere iron crest circular dormers, enclosed porch east classical columns, segmental windows, bays N/S, triangular door east. Photos east porch/tower, south mansard dormers

Model: bespoke `pipeline/manual/77001115.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 215 m2, GERS `9e596991-7acf-44eb-83a6-975d71ee7a2a`).
Eave 3.9 m, total 7.4 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: mansard scaled 0.82 and tower seated at footprint corner after oversize render1.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/77001115.py`; packet `models/oregon/by-gers/9e596991-7acf-44eb-83a6-975d71ee7a2a/model.gltf` +
`metadata.json` (79665 bytes, sha256 fb27f996ae5e60fb…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/77001115.py`: 2.5-story mansard tower/belvedere was a box buried in the mansard slopes; raised belvedere with iron-crest cap and added enclosed-porch columns. Regenerated; render3 viewed (render3). Verdict: Publishable.
