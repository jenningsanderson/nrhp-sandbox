---
nrhp_ref: '03000345'
nrhp_refs_all:
- '03000345'
name: Wigle, Abraham and Mary, House
state: oregon
county: Linn
county_slug: linn
city: Harrisburg
address: 34050 Belts Dr.
gers_id: b2122389-d638-4f66-8cc8-d655c62bcbaf
status: finished
publishable: true
held_reason: null
lon: -123.02507482857143
lat: 44.30137132857143
eave_height_m: 4.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000345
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
source_script: pipeline/manual/03000345.py
model_file: models/oregon/linn/models-by-gers/b2122389-d638-4f66-8cc8-d655c62bcbaf.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.02507482857143
  lat: 44.30137132857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000028f224e99ac15ec0fce7c47993264640ec014e4a9cc15ec0d86d066e93264640b045c1429cc15ec098569e9b9126464035eb313699c15ec09e899fb59126464082e49d4399c15ec0c0f7edda942646403a2f04ef9ac15ec0497fd4cb9426464028f224e99ac15ec0fce7c47993264640
  bbox:
  - -123.0251642
  - 44.3013186
  - -123.0249763
  - 44.3014177
  index_anchor_offset_m: 2.6
---

# 03000345 — Wigle, Abraham and Mary, House

34050 Belts Dr., Harrisburg, Linn County, Oregon.

Status **finished**. GERS `b2122389-d638-4f66-8cc8-d655c62bcbaf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000345.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03000345 — Wigle, Abraham and Mary, House (Harrisburg)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: c.1860 Gothic Revival T-plan 1.5st side-gable front +1st rear ell, centered front-facing gable wall dormer, recessed porch + recessed balcony, lap/shingle siding, 4/4 sash, chimneys removed; photos front + rear ell

Model: bespoke `pipeline/manual/03000345.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 128 m2, GERS `b2122389-d638-4f66-8cc8-d655c62bcbaf`).
Eave 4.0 m, total 7.2 m, roof `gable_prism`.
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


Files: script `pipeline/manual/03000345.py`; packet `models/oregon/by-gers/b2122389-d638-4f66-8cc8-d655c62bcbaf/model.gltf` +
`metadata.json` (51457 bytes, sha256 152dd6faf324a2d0…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: rear-ell roof was a floating white gable slab beside the main side-gable; replaced with a low shed roof over the 1-story ell. Centered wall dormer/recessed porch retained.

Regenerated from bespoke `pipeline/manual/03000345.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
