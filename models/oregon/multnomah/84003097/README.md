---
nrhp_ref: '84003097'
nrhp_refs_all:
- '84003097'
name: Williams, George H., Townhouses
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 133 NW 18th Ave.
gers_id: 3078f2b6-b4a9-49b5-a5cc-952b1712f9d5
status: finished
publishable: true
held_reason: null
lon: -122.689583
lat: 45.5240674
eave_height_m: 8.6
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003097
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84003097.py
model_file: models/oregon/multnomah/models-by-gers/3078f2b6-b4a9-49b5-a5cc-952b1712f9d5.gltf
index: models/oregon/multnomah/index.yaml
---

# 84003097 — Williams, George H., Townhouses

133 NW 18th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3078f2b6-b4a9-49b5-a5cc-952b1712f9d5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003097.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003097 — Williams, George H., Townhouses (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2.5st 3-unit Victorian townhouses 75ft square shiplap, steep hip dormers truncated hips, 2st polygonal/square bays end units, center recessed tower truncated gable, porches chamfered posts; photos E front + south, front + Davis side

Model: bespoke `pipeline/manual/84003097.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 611 m2, GERS `3078f2b6-b4a9-49b5-a5cc-952b1712f9d5`).
Eave 8.6 m, total 14.0 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.


Files: script `pipeline/manual/84003097.py`; packet `models/oregon/by-gers/3078f2b6-b4a9-49b5-a5cc-952b1712f9d5/model.gltf` +
`metadata.json` (186470 bytes, sha256 94de3954ffc85aa6…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: steep hip was a huge flat slab overshooting the 75 ft townhouse block and the center tower was an uncapped slab; hip rebuilt footprint-following and tower given its truncated-gable cap.

Regenerated from bespoke `pipeline/manual/84003097.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
