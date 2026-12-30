---
nrhp_ref: '86000288'
nrhp_refs_all:
- '86000288'
name: Ainsworth, Maud and Belle, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2542 S.W. Hillcrest Dr.
gers_id: 4c2891c6-f594-434f-8bec-240165e0e390
status: finished
publishable: true
held_reason: null
lon: -122.7015621
lat: 45.5075599
eave_height_m: 6.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000288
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
source_script: pipeline/manual/86000288.py
model_file: models/oregon/multnomah/models-by-gers/4c2891c6-f594-434f-8bec-240165e0e390.gltf
index: models/oregon/multnomah/index.yaml
---

# 86000288 — Ainsworth, Maud and Belle, House

2542 S.W. Hillcrest Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `4c2891c6-f594-434f-8bec-240165e0e390`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000288.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000288 — Ainsworth, Maud and Belle, House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Arts/Crafts Chalet 1907 Knighton, 2.5st wood frame, two enormous intersecting steep 45deg gables smaller dormer gables, shingled walls upper, lower faced red brick 1916 flared shingle bell, heavy brackets latticed windows, west 2st gabled bay recessed entrance porch brick piers segmental arches, polygonal bay, massive central brick chimney north gable, octagonal summer dining room. Photos west facade steep gables/brick lower

Model: bespoke `pipeline/manual/86000288.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 392 m2, GERS `4c2891c6-f594-434f-8bec-240165e0e390`).
Eave 6.8 m, total 11.4 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: steep gable scaled 0.74 to irregular footprint.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/86000288.py`; packet `models/oregon/by-gers/4c2891c6-f594-434f-8bec-240165e0e390/model.gltf` +
`metadata.json` (132798 bytes, sha256 e73a12d0cd851f1f…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/86000288.py`: two enormous intersecting steep gables read as one; added perpendicular cross-gable prism, arched recessed porch and enlarged chimney. Regenerated; render3 viewed (render3). Verdict: Publishable.
