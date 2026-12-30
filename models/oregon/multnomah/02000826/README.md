---
nrhp_ref: 02000826
nrhp_refs_all:
- 02000826
name: Cobbs, Frank J. and Maude Louise, Estate
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2424 SW Montgomery Dr.
gers_id: 3197b544-630d-42c7-9452-cfa0bf01c2e0
status: finished
publishable: true
held_reason: null
lon: -122.7027983
lat: 45.5093452
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000826.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000826.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000826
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
source_script: pipeline/manual/02000826.py
model_file: models/oregon/multnomah/models-by-gers/3197b544-630d-42c7-9452-cfa0bf01c2e0.gltf
index: models/oregon/multnomah/index.yaml
---

# 02000826 — Cobbs, Frank J. and Maude Louise, Estate

2424 SW Montgomery Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3197b544-630d-42c7-9452-cfa0bf01c2e0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000826.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000826 — Cobbs, Frank J. and Maude Louise, Estate (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Jacobethan estate: brick English bond main house stone trim, stucco/half-timber telescoping wings+garage wing, gray slate gable roof, fluted chimneys, oriel, leaded casements, Tudor arched entrance; photo estate from drive

Model: bespoke `pipeline/manual/02000826.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 592 m2, GERS `3197b544-630d-42c7-9452-cfa0bf01c2e0`).
Eave 6.4 m, total 9.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: sprawling wing footprint correct but openings sparse/arch trim washed; bay spacing tightened, dormers raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/02000826.py`; packet `models/oregon/by-gers/3197b544-630d-42c7-9452-cfa0bf01c2e0/model.gltf` +
`metadata.json` (389976 bytes, sha256 0a6252596213…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: single fan roof erased telescoping wings, conical turret, oriel entrance porch and loggia; turret, gabled oriel porch, arched loggia front and fluted chimneys added, slate roof.

Regenerated from bespoke `pipeline/manual/02000826.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
