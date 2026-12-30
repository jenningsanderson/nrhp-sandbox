---
nrhp_ref: '90001595'
nrhp_refs_all:
- '90001595'
name: Fetzner, Joseph, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 314 NE. Fetzner St.
gers_id: 3ad2451a-0cd1-49b5-ba2d-b54890028fdd
status: finished
publishable: true
held_reason: null
lon: -123.31894818888888
lat: 42.44701523333333
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001595.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001595.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001595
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
source_script: pipeline/manual/90001595.py
model_file: models/oregon/josephine/models-by-gers/3ad2451a-0cd1-49b5-ba2d-b54890028fdd.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.31894818888888
  lat: 42.44701523333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000118aada069d45ec03c25315239394540887258d06ad45ec01ede736039394540764c82dc6ad45ec0ccfff51b3739454059f157126ad45ec067c4bb1237394540590861246ad45ec0c8aa52c43339454083ec061b68d45ec080b6d5ac333945404e1e60f767d45ec089320a383a394540940ca59b69d45ec0e868554b3a394540118aada069d45ec03c25315239394540
  bbox:
  - -123.3190223
  - 42.4468895
  - -123.3188456
  - 42.4470915
  index_anchor_offset_m: 8.49
---

# 90001595 — Fetzner, Joseph, House

314 NE. Fetzner St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `3ad2451a-0cd1-49b5-ba2d-b54890028fdd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001595.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001595 — Fetzner, Joseph, House (Grants Pass)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne-Eastlake cottage 1894, 1.5st rectangular 67x28ft brick perimeter foundation, shiplap/drop siding, west bay 2 large windows diagonal door pent hood brackets, wrap veranda brick columns spindle/scroll, multi-level hip shake roof 3 hip dormers 2 corbie chimneys Swedish gambrel to north gable, casement half-story. Photos historic veranda/hip, gambrel side

Model: bespoke `pipeline/manual/90001595.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 251 m2, GERS `3ad2451a-0cd1-49b5-ba2d-b54890028fdd`).
Eave 4.2 m, total 7.4 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip scaled 0.88 and azimuth changed toward west veranda.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90001595.py`; packet `models/oregon/by-gers/3ad2451a-0cd1-49b5-ba2d-b54890028fdd/model.gltf` +
`metadata.json` (70151 bytes, sha256 1d34849f7c52abc1…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/90001595.py`: wrap veranda on brick columns and hip dormers were a slab/tiny boxes; added columned veranda runs and west bay. Regenerated; render3 viewed (render3). Verdict: Publishable.
