---
nrhp_ref: '91000060'
nrhp_refs_all:
- '91000060'
name: Fawk, Henry, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 310 Lincoln St. S.
gers_id: 576be188-8e5f-4dcd-8e62-3251de379ee1
status: finished
publishable: true
held_reason: null
lon: -123.04760080000001
lat: 44.9250956
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000060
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
source_script: pipeline/manual/91000060.py
model_file: models/oregon/marion/models-by-gers/576be188-8e5f-4dcd-8e62-3251de379ee1.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04760080000001
  lat: 44.9250956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000fa2b64ae0cc35ec012d89c8367764640369204e10ac35ec0d1e80e62677646403c69e1b20ac35ec06953758f6c764640e8c072840cc35ec0ab4203b16c764640fa2b64ae0cc35ec012d89c8367764640
  bbox:
  - -123.047649
  - 44.92503
  - -123.047528
  - 44.925192
  index_anchor_offset_m: 1.95
---

# 91000060 — Fawk, Henry, House

310 Lincoln St. S., Salem, Marion County, Oregon.

Status **finished**. GERS `576be188-8e5f-4dcd-8e62-3251de379ee1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000060.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000060 — Fawk, Henry, House (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Queen Anne 25x46ft N-S axis cross-gabled east wing, full north porch spindlework, full-width gambrel above porch Palladian window, weatherboard+shingle gables, gabled dormers, corbelled ridge chimney; photo north+east

Model: bespoke `pipeline/manual/91000060.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 153 m2, GERS `576be188-8e5f-4dcd-8e62-3251de379ee1`).
Eave 6.4 m, total 10.2 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: gambrel read as plain gable, dormers cluttered; ridge raised, dormers reduced to Palladian gable dormer. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000060.py`; packet `models/oregon/by-gers/576be188-8e5f-4dcd-8e62-3251de379ee1/model.gltf` +
`metadata.json` (99096 bytes, sha256 921e0e587267…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: full-width gambrel with Palladian window, spindle porch and east cross-gable were absent; gambrel front gablet with arched window, columned porch and cross-gable added.

Regenerated from bespoke `pipeline/manual/91000060.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
