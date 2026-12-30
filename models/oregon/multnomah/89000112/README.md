---
nrhp_ref: '89000112'
nrhp_refs_all:
- '89000112'
name: Parelius, Martin, Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 423--29 and 433--39 SE 28th
gers_id: a756bcba-fdce-4964-b691-944df9aed1cc
status: finished
publishable: true
held_reason: null
lon: -122.6375231
lat: 45.51945248
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000112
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
source_script: pipeline/manual/89000112.py
model_file: models/oregon/multnomah/models-by-gers/a756bcba-fdce-4964-b691-944df9aed1cc.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6375231
  lat: 45.51945248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000098cf50dcca85ec0625ffc7e7bc246409213dcfecba85ec01282fa3b80c24640134548ddcea85ec04739984d80c246408abd61eccea85ec097169a907bc24640098cf50dcca85ec0625ffc7e7bc24640
  bbox:
  - -122.6376296
  - 45.5193938
  - -122.6374509
  - 45.5195405
  index_anchor_offset_m: 2.1
---

# 89000112 — Parelius, Martin, Fourplex

423--29 and 433--39 SE 28th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `a756bcba-fdce-4964-b691-944df9aed1cc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000112.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000112 — Parelius, Martin, Fourplex (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st fourplex rectangular, hip asphalt roof, east face shed dormer flanked by gable dormers shingle-clad, 2 square red-brick chimneys, bevelled shiplap, tripartite windows east facade; photo looking NW at east elevations of pair, matched footprint is one fourplex

Model: bespoke `pipeline/manual/89000112.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 220 m2, GERS `a756bcba-fdce-4964-b691-944df9aed1cc`).
Eave 7.2 m, total 10.4 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: east dormers buried as slots in hip slope; dormers raised/seated on slope. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000112.py`; packet `models/oregon/by-gers/a756bcba-fdce-4964-b691-944df9aed1cc/model.gltf` +
`metadata.json` (148655 bytes, sha256 d6a04b07a978…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: east dormers were buried boxes and second-floor recessed porch/balustrade missing; enlarged shed+gabled dormers and balustraded upper porch added.

Regenerated from bespoke `pipeline/manual/89000112.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
