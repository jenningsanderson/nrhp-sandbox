---
nrhp_ref: '92000660'
nrhp_refs_all:
- '92000660'
name: Vetter, Herman, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5830 SE. Taylor St.
gers_id: fed772bf-bc99-4073-ae43-f99cb583a696
status: finished
publishable: true
held_reason: null
lon: -122.603418
lat: 45.514482
eave_height_m: 6.9
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000660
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
source_script: pipeline/manual/92000660.py
model_file: models/oregon/multnomah/models-by-gers/fed772bf-bc99-4073-ae43-f99cb583a696.gltf
index: models/oregon/multnomah/index.yaml
---

# 92000660 — Vetter, Herman, House

5830 SE. Taylor St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fed772bf-bc99-4073-ae43-f99cb583a696`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000660.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000660 — Vetter, Herman, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st Queen Anne weatherboard, steep gable + projecting E/W gables, square NE turret, 1st wraparound porch Tuscan columns, 2st polygonal bays, fishscale gables, elliptical windows; photos north + west

Model: bespoke `pipeline/manual/92000660.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 155 m2, GERS `fed772bf-bc99-4073-ae43-f99cb583a696`).
Eave 6.9 m, total 10.3 m, roof `gable_prism`.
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


Files: script `pipeline/manual/92000660.py`; packet `models/oregon/by-gers/fed772bf-bc99-4073-ae43-f99cb583a696/model.gltf` +
`metadata.json` (104578 bytes, sha256 f6a13c978ca7f038…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: Queen Anne steep gable, square turret, wraparound porch and polygonal bays all read against the north/west photos; no geometry change (render3 z-buffer confirms turret/porch seating).

Regenerated from bespoke `pipeline/manual/92000660.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
