---
nrhp_ref: '90000278'
nrhp_refs_all:
- '90000278'
name: Wells--Guthrie House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6651 SE. Scott Dr.
gers_id: e0d29282-aa20-4239-b5b6-36cf61e59051
status: finished
publishable: true
held_reason: null
lon: -122.59492651428572
lat: 45.51823918571428
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000278
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000278.py
model_file: models/oregon/multnomah/models-by-gers/e0d29282-aa20-4239-b5b6-36cf61e59051.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59492651428572
  lat: 45.51823918571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000cd6960f511a65ec0ff5481ff52c24640bb2c81ef11a65ec02cadd05158c246408b46883c13a65ec07fab2b5558c2464008c4904113a65ec08c1766fc56c24640b4603d4915a65ec039190bf956c24640d1be034d15a65ec0a651370653c24640cd6960f511a65ec0ff5481ff52c24640
  bbox:
  - -122.5950501
  - 45.5181579
  - -122.5948447
  - 45.5183207
  index_anchor_offset_m: 2.77
---

# 90000278 — Wells--Guthrie House

6651 SE. Scott Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e0d29282-aa20-4239-b5b6-36cf61e59051`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000278.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000278 — Wells--Guthrie House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st wood-shingle Arts&Crafts L-plan facing south, hipped-gable/gable roof, shed dormer front, large front bay, recessed gabled front porch, 3-sided rear stair tower; photo SE elevation

Model: bespoke `pipeline/manual/90000278.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 243 m2, GERS `e0d29282-aa20-4239-b5b6-36cf61e59051`).
Eave 7.0 m, total 10.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: south front/porch faced away, hip read as slab; camera to SE 3/4, ridge raised, shed dormer raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/90000278.py`; packet `models/oregon/by-gers/e0d29282-aa20-4239-b5b6-36cf61e59051/model.gltf` +
`metadata.json` (112646 bytes, sha256 8b495afa0c51…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: hip slab hid the open south gable, shed dormer, front bay and rear stair tower; front gablet, wide shed dormer, bay and three-sided rear tower added.

Regenerated from bespoke `pipeline/manual/90000278.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
