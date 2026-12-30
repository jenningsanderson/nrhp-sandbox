---
nrhp_ref: '11000329'
nrhp_refs_all:
- '11000329'
name: Williams, Lew, Chevrolet Dealership
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 2020 Franklin Blvd.
gers_id: e588cd1f-01dc-49d7-9cd8-1f61fdee2772
status: held
publishable: false
held_reason: Footprint 4381m2/65x119m merges oval display pavilion with 1949 bottling/service plant and
  additions; modelled on footprint, needs rematch to pavilion
lon: -123.0624096
lat: 44.0442184
eave_height_m: 4.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000329
quality:
  verdict: held
  held_reason: Footprint 4381m2/65x119m merges oval display pavilion with 1949 bottling/service plant
    and additions; modelled on footprint, needs rematch to pavilion
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint-merged-pavilion-service-plant
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 4381m2/65x119m merges oval display pavilion
    with 1949 bottling/service plant and additions; modelled on footprint, needs rematch to pavilion |
    Verdict: HELD after independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/11000329.py
model_file: models/oregon/lane/models-by-gers/e588cd1f-01dc-49d7-9cd8-1f61fdee2772.gltf
index: models/oregon/lane/index.yaml
---

# 11000329 — Williams, Lew, Chevrolet Dealership

2020 Franklin Blvd., Eugene, Lane County, Oregon.

Status **held** — held: Footprint 4381m2/65x119m merges oval display pavilion with 1949 bottling/service plant and additions; modelled on footprint, needs rematch to pavilion. GERS `e588cd1f-01dc-49d7-9cd8-1f61fdee2772`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000329.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-pavilion-service-plant

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 4381m2/65x119m merges oval display pavilion with 1949 bottling/service plant and additions; modelled on footprint, needs rematch to pavilion | Verdict: HELD after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000329 — Williams, Lew, Chevrolet Dealership (Eugene)**

Verdict: HELD — Footprint 4381m2/65x119m merges oval display pavilion with 1949 bottling/service plant and additions; modelled on footprint, needs rematch to pavilion

Source: NPS nomination Text with embedded photos (Photos PDF not digitized). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 1st oval glass display pavilion floor-ceiling windows N/E/W, flying potato-chip roof 7ft overhangs flared ends, concrete plinth 140x50ft, attached to 1949 Coca-Cola/service plant; embedded photos in Text (Photos PDF not digitized) service/steps/interior viewed

Model: bespoke `pipeline/manual/11000329.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 4381 m2, GERS `e588cd1f-01dc-49d7-9cd8-1f61fdee2772`).
Eave 4.8 m, total 6.2 m, roof `flat`.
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
Footprint mismatch: footprint-merged-pavilion-service-plant — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/11000329.py`; packet `models/oregon/by-gers/e588cd1f-01dc-49d7-9cd8-1f61fdee2772/model.gltf` +
`metadata.json` (247827 bytes, sha256 7032d1ddea71b075…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 4381m2/65x119m merges oval display pavilion with 1949 bottling/service plant and additions; modelled on footprint, needs rematch to pavilion.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/11000329.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
