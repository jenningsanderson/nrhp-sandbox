---
nrhp_ref: '87000403'
nrhp_refs_all:
- '87000403'
name: Palmer House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 600 Ferry St.
gers_id: ddb2d6ca-073c-4590-b2ef-d3a46c2bd17c
status: finished
publishable: true
held_reason: null
lon: -123.07968311111111
lat: 45.217973444444446
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000403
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
source_script: pipeline/manual/87000403.py
model_file: models/oregon/yamhill/models-by-gers/ddb2d6ca-073c-4590-b2ef-d3a46c2bd17c.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07968311111111
  lat: 45.217973444444446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000008d2ac3b81bc55ec007b7b585e79b46403447567e19c55ec0c172840ce49b46407079ac1919c55ec0c72fbc92e49b4640d672672618c55ec0276c3f19e39b4640dd7d8e8f16c55ec09d685721e59b464029b3412619c55ec0b8e52329e99b46405ef415a419c55ec071395e81e89b46401cebe2361ac55ec03bc43f6ce99b46408d2ac3b81bc55ec007b7b585e79b4640
  bbox:
  - -123.079817
  - 45.217868
  - -123.079502
  - 45.218061
  index_anchor_offset_m: 2.0
---

# 87000403 — Palmer House

600 Ferry St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `ddb2d6ca-073c-4590-b2ef-d3a46c2bd17c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000403.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000403 — Palmer House (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination/inventory: T-plan 2st Classic Revival shiplap 5 asymmetrical front bays, brick foundation, wood-shingle gable boxed eaves, 2 brick chimneys, 2st centered portico 6 turned columns gable roof, diamond center window, shutters; photos south front + portico

Model: bespoke `pipeline/manual/87000403.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 260 m2, GERS `ddb2d6ca-073c-4590-b2ef-d3a46c2bd17c`).
Eave 6.6 m, total 9.2 m, roof `gable_prism`.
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


Files: script `pipeline/manual/87000403.py`; packet `models/oregon/by-gers/ddb2d6ca-073c-4590-b2ef-d3a46c2bd17c/model.gltf` +
`metadata.json` (112183 bytes, sha256 6cdcb703d321c8e9…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: main gable prism overshot the T-plan; rebuilt footprint-following, 2-story portico retained.

Regenerated from bespoke `pipeline/manual/87000403.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
