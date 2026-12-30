---
nrhp_ref: '98000952'
nrhp_refs_all:
- '98000952'
name: Wilson, A.K., Building
state: oregon
county: Polk
county_slug: polk
city: Dallas
address: 887 Main St.
gers_id: d202de00-2b4f-42ce-8f85-32432b773f94
status: held
publishable: false
held_reason: Footprint 3998m2/59x93m merges 2st 9-bay Wilson Building with whole adjoining block; modelled
  on footprint, needs rematch
lon: -123.3171628
lat: 44.9210465
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000952.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000952.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000952
quality:
  verdict: held
  held_reason: Footprint 3998m2/59x93m merges 2st 9-bay Wilson Building with whole adjoining block; modelled
    on footprint, needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint-merged-block
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 3998m2/59x93m merges 2st 9-bay Wilson Building
    with whole adjoining block; modelled on footprint, needs rematch | Verdict: HELD after independent
    review.'
sculpt: sculpt.py
source_script: pipeline/manual/98000952.py
model_file: models/oregon/polk/models-by-gers/d202de00-2b4f-42ce-8f85-32432b773f94.gltf
index: models/oregon/polk/index.yaml
---

# 98000952 — Wilson, A.K., Building

887 Main St., Dallas, Polk County, Oregon.

Status **held** — held: Footprint 3998m2/59x93m merges 2st 9-bay Wilson Building with whole adjoining block; modelled on footprint, needs rematch. GERS `d202de00-2b4f-42ce-8f85-32432b773f94`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000952.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-block

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 3998m2/59x93m merges 2st 9-bay Wilson Building with whole adjoining block; modelled on footprint, needs rematch | Verdict: HELD after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000952 — Wilson, A.K., Building (Dallas)**

Verdict: HELD — Footprint 3998m2/59x93m merges 2st 9-bay Wilson Building with whole adjoining block; modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st brick east facade 9 bays pilasters, 2 storefronts, sill band, recessed panels, cast-iron bracketed cornice, flat parapet roof, south Court St 6 bays segmental arches; photos SE + east elevation

Model: bespoke `pipeline/manual/98000952.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 3998 m2, GERS `d202de00-2b4f-42ce-8f85-32432b773f94`).
Eave 8.2 m, total 9.0 m, roof `flat`.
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
Footprint mismatch: footprint-merged-block — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/98000952.py`; packet `models/oregon/by-gers/d202de00-2b4f-42ce-8f85-32432b773f94/model.gltf` +
`metadata.json` (432006 bytes, sha256 d4aa55a289ced219…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 3998m2/59x93m merges 2st 9-bay Wilson Building with whole adjoining block; modelled on footprint, needs rematch.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/98000952.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
