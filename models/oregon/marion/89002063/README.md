---
nrhp_ref: '89002063'
nrhp_refs_all:
- '89002063'
name: Collins, George, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1340 Chemeketa St. NE.
gers_id: f560d228-4015-4834-9cd9-009ce6bf6fc2
status: finished
publishable: true
held_reason: null
lon: -123.02421042857144
lat: 44.93846871428571
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002063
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
source_script: pipeline/manual/89002063.py
model_file: models/oregon/marion/models-by-gers/f560d228-4015-4834-9cd9-009ce6bf6fc2.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.02421042857144
  lat: 44.93846871428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000b2be81c98dc15ec068ec4b361e78464017b83cd68cc15ec0749a05da1d7846404d13b69f8cc15ec061fbc9181f7846408388d4b48bc15ec03e25e7c41e7846406b60ab048bc15ec0e82e89b322784640d0f1d1e28cc15ec02fdb4e5b23784640b2be81c98dc15ec068ec4b361e784640
  bbox:
  - -123.024279
  - 44.938411
  - -123.02411
  - 44.938579
  index_anchor_offset_m: 4.23
---

# 89002063 — Collins, George, House

1340 Chemeketa St. NE., Salem, Marion County, Oregon.

Status **finished**. GERS `f560d228-4015-4834-9cd9-009ce6bf6fc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89002063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89002063 — Collins, George, House (Salem)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne-Eastlake 2st+full attic daylight basement, 28x55ft, cedar steep 12/12 roof 3 gables brackets dentils, north gable sunburst, east 2st bay chimney, fishscale shingles 2nd/drop siding 1st, brick foundation, north main 1st+2nd porches double doors. Photos north porches/gable, east bay

Model: bespoke `pipeline/manual/89002063.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 147 m2, GERS `f560d228-4015-4834-9cd9-009ce6bf6fc2`).
Eave 6.6 m, total 10.8 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: roof form/centering, feature placement, chimney/dormer seating, band/porch proportions checked against photos and adjusted.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89002063.py`; packet `models/oregon/by-gers/f560d228-4015-4834-9cd9-009ce6bf6fc2/model.gltf` +
`metadata.json` (94763 bytes, sha256 b98686a556ead728…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/89002063.py`: double north porches were stacked slabs and east two-story bay/chimney read weakly; added columned porches and bay. Regenerated; render3 viewed (render3). Verdict: Publishable.
