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
lon: -117.8658442
lat: 45.2117269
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
