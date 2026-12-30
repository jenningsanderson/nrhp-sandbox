---
nrhp_ref: '85003035'
nrhp_refs_all:
- '85003035'
name: Old First National Bank of Prineville, and Foster and Hyde Store
state: oregon
county: Crook
county_slug: crook
city: Prineville
address: 247 N. Main St.
gers_id: 5a08c62d-2d7c-4c3d-bf59-c4fdc6686022
status: held
publishable: false
held_reason: Footprint 879m2/25x34.7m oversize vs 50x80ft tax lot (372m2) bank+store; merges adjacent
  mass, needs rematch
lon: -120.8474174
lat: 44.302661
eave_height_m: 6.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003035
quality:
  verdict: held
  held_reason: Footprint 879m2/25x34.7m oversize vs 50x80ft tax lot (372m2) bank+store; merges adjacent
    mass, needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 879m2/25x34.7m oversize vs 50x80ft tax lot
    (372m2) bank+store; merges adjacent mass, needs rematch | Verdict: HELD after independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/85003035.py
model_file: models/oregon/crook/models-by-gers/5a08c62d-2d7c-4c3d-bf59-c4fdc6686022.gltf
index: models/oregon/crook/index.yaml
---

# 85003035 — Old First National Bank of Prineville, and Foster and Hyde Store

247 N. Main St., Prineville, Crook County, Oregon.

Status **held** — held: Footprint 879m2/25x34.7m oversize vs 50x80ft tax lot (372m2) bank+store; merges adjacent mass, needs rematch. GERS `5a08c62d-2d7c-4c3d-bf59-c4fdc6686022`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003035.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 879m2/25x34.7m oversize vs 50x80ft tax lot (372m2) bank+store; merges adjacent mass, needs rematch | Verdict: HELD after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003035 — Old First National Bank of Prineville, and Foster and Hyde Store (Prineville)**

Verdict: HELD — Footprint 879m2/25x34.7m oversize vs 50x80ft tax lot (372m2) bank+store; merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 1st quarry-faced basalt bank 30x80ft bowed corner entrance, semicircular/elliptical arched bays radiating voussoirs, cast-stone frieze modillion cornice parapet crest, adjoining brick Italianate store; photos north face Third St + west end

Model: bespoke `pipeline/manual/85003035.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 879 m2, GERS `5a08c62d-2d7c-4c3d-bf59-c4fdc6686022`).
Eave 6.6 m, total 7.4 m, roof `flat`.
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
Footprint mismatch: footprint-oversize-merged — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/85003035.py`; packet `models/oregon/by-gers/5a08c62d-2d7c-4c3d-bf59-c4fdc6686022/model.gltf` +
`metadata.json` (113790 bytes, sha256 114e2422f8df5d11…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 879m2/25x34.7m oversize vs 50x80ft tax lot (372m2) bank+store; merges adjacent mass, needs rematch.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/85003035.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
