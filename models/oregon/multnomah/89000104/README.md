---
nrhp_ref: '89000104'
nrhp_refs_all:
- '89000104'
name: Scott, Leslie M., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2936 SE Taylor
gers_id: 21f649b3-0fbc-4a85-a2e1-8c6c33af8b89
status: finished
publishable: true
held_reason: null
lon: -122.6352852
lat: 45.51477826
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000104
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
source_script: pipeline/manual/89000104.py
model_file: models/oregon/multnomah/models-by-gers/21f649b3-0fbc-4a85-a2e1-8c6c33af8b89.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6352852
  lat: 45.51477826
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000002d5679a7a7a85ec074232c2ae2c14640459847a3a7a85ec0484a1f5fe7c14640fc83edcca9a85ec030085163e7c14640e5411fd1a9a85ec05de15d2ee2c146402d5679a7a7a85ec074232c2ae2c14640
  bbox:
  - -122.6353648
  - 45.5147145
  - -122.6352318
  - 45.5148739
  index_anchor_offset_m: 2.04
---

# 89000104 — Scott, Leslie M., House

2936 SE Taylor, Portland, Multnomah County, Oregon.

Status **finished**. GERS `21f649b3-0fbc-4a85-a2e1-8c6c33af8b89`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000104.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000104 — Scott, Leslie M., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st shingle Craftsman 35x45ft, gable roof 2 gabled dormers, full-length front porch stone balustrade semi-circular NW arch, projecting bays, 2 chimneys; photo looking SW at north elevation

Model: bespoke `pipeline/manual/89000104.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 182 m2, GERS `21f649b3-0fbc-4a85-a2e1-8c6c33af8b89`).
Eave 7.0 m, total 10.2 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: front porch/dormers faced away and roof over-steep over porch-inclusive footprint; camera to NW 3/4, dormers raised on slope, ridge lowered. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000104.py`; packet `models/oregon/by-gers/21f649b3-0fbc-4a85-a2e1-8c6c33af8b89/model.gltf` +
`metadata.json` (103574 bytes, sha256 4f3b05df61e9…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: full-length front porch was a postless slab and gabled dormers were buried; stone-balustrade porch with columns, enlarged dormers and exterior west chimney added.

Regenerated from bespoke `pipeline/manual/89000104.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
