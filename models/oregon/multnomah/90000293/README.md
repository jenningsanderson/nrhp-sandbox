---
nrhp_ref: '90000293'
nrhp_refs_all:
- '90000293'
name: Weist Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 209 NW. 23rd Ave.
gers_id: 86b40128-3a55-4e51-9d9b-b74a84340490
status: finished
publishable: true
held_reason: null
lon: -122.69867007692308
lat: 45.524422561538465
eave_height_m: 10.6
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000293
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
source_script: pipeline/manual/90000293.py
model_file: models/oregon/multnomah/models-by-gers/86b40128-3a55-4e51-9d9b-b74a84340490.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69867007692308
  lat: 45.524422561538465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000020000000d000000f6251b0fb6ac5ec09c0d43f520c34640f66dd27eb5ac5ec0ef0b9ef820c34640d30a1d85b5ac5ec041bc091923c34640eab9e067b7ac5ec01e424b0d23c346407e79b768b7ac5ec04d501e7123c34640594fadbebaac5ec0595afc5c23c346402fb9f6aabaac5ec0684ea8f11cc3464055fa0967b7ac5ec05c44ca051dc34640b4194c68b7ac5ec0e555e7621dc34640d3f31373b5ac5ec009d0a56e1dc34640af905e79b5ac5ec079c7ce801fc346400e68e90ab6ac5ec025c9737d1fc34640f6251b0fb6ac5ec09c0d43f520c34640050000008adfb99cb7ac5ec0f0c91efc1fc3464000aebf80b9ac5ec02553aae91fc34640f48cd882b9ac5ec049579f6120c34640491e3e9fb7ac5ec013ce137420c346408adfb99cb7ac5ec0f0c91efc1fc34640
  bbox:
  - -122.698898
  - 45.5243208
  - -122.6985748
  - 45.5245191
  index_anchor_offset_m: 0.9
---

# 90000293 — Weist Apartments

209 NW. 23rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `86b40128-3a55-4e51-9d9b-b74a84340490`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000293.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000293 — Weist Apartments (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 3st Colonial Revival brick/stucco U/H-plan, east front, 2st triple Ionic column-cluster porches +3rd balcony, rusticated brick plinth, dentil cornice, shed dormer row; photos east front columns

Model: bespoke `pipeline/manual/90000293.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 491 m2, GERS `86b40128-3a55-4e51-9d9b-b74a84340490`).
Eave 10.6 m, total 12.3 m, roof `hip_prism`.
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


Files: script `pipeline/manual/90000293.py`; packet `models/oregon/by-gers/86b40128-3a55-4e51-9d9b-b74a84340490/model.gltf` +
`metadata.json` (271095 bytes, sha256 39b192101dd73595…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: hip slab floated over the U/H-plan; rebuilt footprint-following hip so dormer row and column porches read against the roof.

Regenerated from bespoke `pipeline/manual/90000293.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
