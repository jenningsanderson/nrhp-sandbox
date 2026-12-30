---
nrhp_ref: 08001264
nrhp_refs_all:
- 08001264
name: Young, John Quincy Adams and Elizabeth, House
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 12050 NW Cornell Rd.
gers_id: fa4da886-00e7-40d4-835f-b2f7fbca89fe
status: finished
publishable: true
held_reason: null
lon: -122.80065113846155
lat: 45.526754284615386
eave_height_m: 4.3
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001264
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
source_script: pipeline/manual/08001264.py
model_file: models/oregon/washington/models-by-gers/fa4da886-00e7-40d4-835f-b2f7fbca89fe.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.80065113846155
  lat: 45.526754284615386
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000e03d51233eb35ec0705e9cf86ac3464010c2ed1a3eb35ec0c933d4cd6ac34640ffa4ebd33bb35ec0d5db55fe6bc3464017cd14843cb35ec03953d7906ec3464010dc92663db35ec0154fe2186ec3464052cb20883db35ec0df4f8d976ec346406fca260a3eb35ec0c8b19a536ec346402edb98e83db35ec09270c6d56dc3464027ea16cb3eb35ec0042ca85e6dc346408dc92c8c3eb35ec046aba45f6cc34640c8e1dddb3eb35ec00ac105346cc34640ecd1657b3eb35ec00bf54fcb6ac34640e03d51233eb35ec0705e9cf86ac34640
  bbox:
  - -122.8007116
  - 45.5266966
  - -122.8005266
  - 45.5268125
  index_anchor_offset_m: 2.47
---

# 08001264 — Young, John Quincy Adams and Elizabeth, House

12050 NW Cornell Rd., Portland, Washington County, Oregon.

Status **finished**. GERS `fa4da886-00e7-40d4-835f-b2f7fbca89fe`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001264.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08001264 — Young, John Quincy Adams and Elizabeth, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: c.1863 1.5st vernacular plank/clapboard, north front symmetrical central door flanked sash +3 attic windows, gable-end E/W openings, narrow gabled stoop porch, west kitchen porch; photos front + gable end

Model: bespoke `pipeline/manual/08001264.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 121 m2, GERS `fa4da886-00e7-40d4-835f-b2f7fbca89fe`).
Eave 4.3 m, total 7.9 m, roof `gable_prism`.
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


Files: script `pipeline/manual/08001264.py`; packet `models/oregon/by-gers/fa4da886-00e7-40d4-835f-b2f7fbca89fe/model.gltf` +
`metadata.json` (46193 bytes, sha256 a75dd3b29d5e6489…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: gable prism was mis-yawed against the plank house footprint; rebuilt footprint-following.

Regenerated from bespoke `pipeline/manual/08001264.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
