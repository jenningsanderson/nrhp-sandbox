---
nrhp_ref: '99001002'
nrhp_refs_all:
- '99001002'
name: Witten, T.M., and Emma, Drug Store--House
state: oregon
county: Marion
county_slug: marion
city: Jefferson
address: 104 N. Main St.
gers_id: 7ecadc61-12f3-4134-8cc5-03637911bfa6
status: finished
publishable: true
held_reason: null
lon: -123.01199883076923
lat: 44.717419607692314
eave_height_m: 4.3
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001002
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
source_script: pipeline/manual/99001002.py
model_file: models/oregon/marion/models-by-gers/7ecadc61-12f3-4134-8cc5-03637911bfa6.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.01199883076923
  lat: 44.717419607692314
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000009b8f6b43c5c05ec075b05989d45b4640943c8d6ac7c05ec0e1f08288d45b4640943c8d6ac7c05ec02300ee68d25b4640891e42a6c6c05ec02300ee68d25b4640891e42a6c6c05ec0b2440ce0d25b4640bbe53455c1c05ec04704e3e0d25b4640bbe53455c1c05ec052c0d1e9d45b4640fcba1d2bc2c05ec052c0d1e9d45b4640fcba1d2bc2c05ec0d4e06c29d65b46404e82925dc4c05ec03f219628d65b46404e82925dc4c05ec0bcb84379d55b46409b8f6b43c5c05ec0bcb84379d55b46409b8f6b43c5c05ec075b05989d45b4640
  bbox:
  - -123.0121714
  - 44.7173587
  - -123.0118001
  - 44.7174732
  index_anchor_offset_m: 2.57
---

# 99001002 — Witten, T.M., and Emma, Drug Store--House

104 N. Main St., Jefferson, Marion County, Oregon.

Status **finished**. GERS `7ecadc61-12f3-4134-8cc5-03637911bfa6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99001002.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99001002 — Witten, T.M., and Emma, Drug Store--House (Jefferson)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: Western Falsefront/Italianate wood store shiplap, false front overhanging bracketed cornice, 2/2 storefront windows bulkheads, setback bungalow residence front porch paired sash gabled dormer; photos front east store+house

Model: bespoke `pipeline/manual/99001002.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 249 m2, GERS `7ecadc61-12f3-4134-8cc5-03637911bfa6`).
Eave 4.3 m, total 7.4 m, roof `gable_prism`.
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


Files: script `pipeline/manual/99001002.py`; packet `models/oregon/by-gers/7ecadc61-12f3-4134-8cc5-03637911bfa6/model.gltf` +
`metadata.json` (69225 bytes, sha256 657c607c1b4a535a…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: false-front store with bracketed cornice beside the setback bungalow residence reads correctly; no geometry change.

Regenerated from bespoke `pipeline/manual/99001002.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
