---
nrhp_ref: '85003028'
nrhp_refs_all:
- '85003028'
name: Woods and Caples General Store
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: 2020 Main St.
gers_id: 85b953de-5e22-48f9-832e-436593efad9f
status: held
publishable: false
held_reason: Footprint 347m2/28x12.8m merges 2st store with detached 1913 warehouse across 10ft gap into
  one rectangle; modelled on footprint, needs rematch
lon: -123.1123927
lat: 45.5202192
eave_height_m: 8.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003028
quality:
  verdict: held
  held_reason: Footprint 347m2/28x12.8m merges 2st store with detached 1913 warehouse across 10ft gap
    into one rectangle; modelled on footprint, needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint-merged-store-warehouse
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 347m2/28x12.8m merges 2st store with detached
    1913 warehouse across 10ft gap into one rectangle; modelled on footprint, needs rematch | Verdict:
    HELD after independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/85003028.py
model_file: models/oregon/washington/models-by-gers/85b953de-5e22-48f9-832e-436593efad9f.gltf
index: models/oregon/washington/index.yaml
---

# 85003028 — Woods and Caples General Store

2020 Main St., Forest Grove, Washington County, Oregon.

Status **held** — held: Footprint 347m2/28x12.8m merges 2st store with detached 1913 warehouse across 10ft gap into one rectangle; modelled on footprint, needs rematch. GERS `85b953de-5e22-48f9-832e-436593efad9f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003028.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-store-warehouse

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 347m2/28x12.8m merges 2st store with detached 1913 warehouse across 10ft gap into one rectangle; modelled on footprint, needs rematch | Verdict: HELD after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003028 — Woods and Caples General Store (Forest Grove)**

Verdict: HELD — Footprint 347m2/28x12.8m merges 2st store with detached 1913 warehouse across 10ft gap into one rectangle; modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st Italianate brick store east facade 3 projecting 2nd-floor bays paired sash, storefront diagonal entry, brick pilasters modillions, dentiled beltcourse, bracketed cornice pent roof, detached warehouse rear; photos principal east facade

Model: bespoke `pipeline/manual/85003028.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 347 m2, GERS `85b953de-5e22-48f9-832e-436593efad9f`).
Eave 8.8 m, total 9.6 m, roof `flat`.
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
Footprint mismatch: footprint-merged-store-warehouse — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/85003028.py`; packet `models/oregon/by-gers/85b953de-5e22-48f9-832e-436593efad9f/model.gltf` +
`metadata.json` (114044 bytes, sha256 ca0657c7f5e845e6…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 347m2/28x12.8m merges 2st store with detached 1913 warehouse across 10ft gap into one rectangle; modelled on footprint, needs rematch.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/85003028.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
