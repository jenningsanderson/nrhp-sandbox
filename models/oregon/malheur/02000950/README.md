---
nrhp_ref: 02000950
nrhp_refs_all:
- 02000950
name: Vale Drug Store
state: oregon
county: Malheur
county_slug: malheur
city: Vale
address: 158 Main St. N
gers_id: c259be33-f877-4f72-afb7-f2f868b765e1
status: held
publishable: false
held_reason: Footprint 450m2/16x29m merges 28x94ft (245m2) 2st store with 1st north/east additions and
  adjacent mass; modelled on footprint, needs rematch
lon: -117.239917
lat: 43.9820947
eave_height_m: 7.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000950
quality:
  verdict: held
  held_reason: Footprint 450m2/16x29m merges 28x94ft (245m2) 2st store with 1st north/east additions and
    adjacent mass; modelled on footprint, needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint-merged-additions
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 450m2/16x29m merges 28x94ft (245m2) 2st store
    with 1st north/east additions and adjacent mass; modelled on footprint, needs rematch | Verdict: HELD
    after independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/02000950.py
model_file: models/oregon/malheur/models-by-gers/c259be33-f877-4f72-afb7-f2f868b765e1.gltf
index: models/oregon/malheur/index.yaml
---

# 02000950 — Vale Drug Store

158 Main St. N, Vale, Malheur County, Oregon.

Status **held** — held: Footprint 450m2/16x29m merges 28x94ft (245m2) 2st store with 1st north/east additions and adjacent mass; modelled on footprint, needs rematch. GERS `c259be33-f877-4f72-afb7-f2f868b765e1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000950.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-additions

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 450m2/16x29m merges 28x94ft (245m2) 2st store with 1st north/east additions and adjacent mass; modelled on footprint, needs rematch | Verdict: HELD after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000950 — Vale Drug Store (Vale)**

Verdict: HELD — Footprint 450m2/16x29m merges 28x94ft (245m2) 2st store with 1st north/east additions and adjacent mass; modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st Commercial 28x94ft, cream/red tuff stone 1st, red brick 2nd, belt course, brick entablature parapet flat roof, corner arched entry, south 2 display+3 upper, west 6 upper; photos historic+ext

Model: bespoke `pipeline/manual/02000950.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 450 m2, GERS `c259be33-f877-4f72-afb7-f2f868b765e1`).
Eave 7.4 m, total 8.0 m, roof `flat`.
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
Footprint mismatch: footprint-merged-additions — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/02000950.py`; packet `models/oregon/by-gers/c259be33-f877-4f72-afb7-f2f868b765e1/model.gltf` +
`metadata.json` (130095 bytes, sha256 680f87ab12fb514d…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 450m2/16x29m merges 28x94ft (245m2) 2st store with 1st north/east additions and adjacent mass; modelled on footprint, needs rematch.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/02000950.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
