---
nrhp_ref: '91001565'
nrhp_refs_all:
- '91001565'
name: Dorris Apartments
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 963 Ferry Ln.
gers_id: c67b0fd6-f440-4f4d-aa49-83a9d1711352
status: finished
publishable: true
held_reason: null
lon: -123.08476152857143
lat: 44.049182557142856
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001565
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
source_script: pipeline/manual/91001565.py
model_file: models/oregon/lane/models-by-gers/c67b0fd6-f440-4f4d-aa49-83a9d1711352.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08476152857143
  lat: 44.049182557142856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000bdf847846bc55ec054e9825550064640e0b1e9526dc55ec0e9a8595650064640e0b1e9526dc55ec0dd5cfc6d4f064640ceb925836dc55ec0dd5cfc6d4f064640981991836dc55ec06d1d1cec4d064640b6323c516dc55ec06d1d1cec4d064640b6323c516dc55ec0afca2a114d0646406f9ae3816dc55ec0afca2a114d064640045aba826dc55ec0109d54ea480646409ed964436dc55ec0109d54ea480646409ed964436dc55ec0299da3e9470646401b857f6c6dc55ec0299da3e9470646401b857f6c6dc55ec094111780460646400aec7b1e6dc55ec094111780460646400aec7b1e6dc55ec0596f2fc445064640abd271906bc55ec0596f2fc4450646407632dd906bc55ec0f7f2f1bf4b0646407c09ba626bc55ec0f7f2f1bf4b064640b1a94e626bc55ec05b3c612e4e0646408858b3846bc55ec05b3c612e4e064640bdf847846bc55ec054e9825550064640
  bbox:
  - -123.0848092
  - 44.0490041
  - -123.0846792
  - 44.0493267
  index_anchor_offset_m: 4.42
---

# 91001565 — Dorris Apartments

963 Ferry Ln., Eugene, Lane County, Oregon.

Status **finished**. GERS `c67b0fd6-f440-4f4d-aa49-83a9d1711352`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001565.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001565 — Dorris Apartments (Eugene)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st apartments west-facing rectangular, complex gable composition shingles, peach stucco/beveled siding, dormers half-timber brackets overhanging gables, 4 projecting front bays intersecting gables; photo NE corner

Model: bespoke `pipeline/manual/91001565.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 333 m2, GERS `c67b0fd6-f440-4f4d-aa49-83a9d1711352`).
Eave 6.4 m, total 10.2 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: complex gable shallow, dormers small; ridge raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91001565.py`; packet `models/oregon/by-gers/c67b0fd6-f440-4f4d-aa49-83a9d1711352/model.gltf` +
`metadata.json` (171566 bytes, sha256 64363a472253…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: four projecting front bays with intersecting gables were buried dormers on a long slab; front bay/gablet rhythm and enlarged dormers added.

Regenerated from bespoke `pipeline/manual/91001565.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
