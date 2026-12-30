---
nrhp_ref: '91000798'
nrhp_refs_all:
- '91000798'
name: Smith, Blaine, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5219 SE. Belmont St.
gers_id: 7e668831-b2d8-447d-8d76-f363c1e1da57
status: finished
publishable: true
held_reason: null
lon: -122.6092095
lat: 45.51684566111111
eave_height_m: 6.3
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000798.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000798.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000798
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
source_script: pipeline/manual/91000798.py
model_file: models/oregon/multnomah/models-by-gers/7e668831-b2d8-447d-8d76-f363c1e1da57.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6092095
  lat: 45.51684566111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000012000000fc3acb87fba65ec03843160e29c24640ae523019fda65ec068f5c42929c246408ad8710dfda65ec0fc9af6de29c2464043e158bcfda65ec03e5c72dc29c246406cd33318fea65ec074b7eba529c24640dd747055fea65ec0b5ee303729c246403073cb58fea65ec0b5c01e1329c246405a09826cfea65ec0b5c01e1329c246402569ed6cfea65ec08cb73aa528c2464018737c59ffa65ec0b079b02028c246407792be5affa65ec0bde5eac726c246400d271f71fea65ec0fea666c526c24640ad07dd6ffea65ec011bc6b1a25c24640e496a0d0fca65ec011bc6b1a25c24640a31ddc42fca65ec0ed6fbf3225c2464027c0b0fcf9a65ec005b28d2e25c24640d3c155f9f9a65ec07a04920b29c24640fc3acb87fba65ec03843160e29c24640
  bbox:
  - -122.6093356
  - 45.5167573
  - -122.6090072
  - 45.5169028
  index_anchor_offset_m: 3.49
---

# 91000798 — Smith, Blaine, House

5219 SE. Belmont St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7e668831-b2d8-447d-8d76-f363c1e1da57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000798.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000798 — Smith, Blaine, House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Jacobethan/Arts-Crafts 1909, 2st+basement+attic 40x63ft rectangular wings, red brick Flemish 1st/stucco half-timber 2nd, steep gable intersecting front/rear gables shed dormers, south front 4 bays off-center gable oriel 5 casements over gabled porch, porte cochere west, sun porch east, brick chimney front. Photos south/west + east gable

Model: bespoke `pipeline/manual/91000798.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 320 m2, GERS `7e668831-b2d8-447d-8d76-f363c1e1da57`).
Eave 6.3 m, total 10.9 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable ridge rotated to long footprint axis.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/91000798.py`; packet `models/oregon/by-gers/7e668831-b2d8-447d-8d76-f363c1e1da57/model.gltf` +
`metadata.json` (106853 bytes, sha256 b56288d84eaaf3b2…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/91000798.py`: bounding-box gable slab hid the intersecting front gable, oriel and gabled porch; rebuilt footprint-following gable, added front gablet/oriel/porch columns. Regenerated; render3 viewed (render3). Verdict: Publishable.
