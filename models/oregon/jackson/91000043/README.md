---
nrhp_ref: '91000043'
nrhp_refs_all:
- '91000043'
name: Corning Court Ensemble
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 5--16 Corning Ct.
gers_id: 24cb05d4-1b20-43ef-9039-c8deaad4fa8d
status: held
publishable: false
held_reason: 'Ensemble footprint identity unestablished: 5 Overture polygons (old 24cb05d4 merges several
  houses) vs 8-lot Corning Court Ensemble; sculpted ensemble held, footprint-fit 2/5, needs per-house
  split/rematch in latest Overture 2026-12-16.0.'
lon: -122.8644894273502
lat: 42.327590738339396
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000043
quality:
  verdict: held
  held_reason: 'Ensemble footprint identity unestablished: 5 Overture polygons (old 24cb05d4 merges several
    houses) vs 8-lot Corning Court Ensemble; sculpted ensemble held, footprint-fit 2/5, needs per-house
    split/rematch in latest Overture 2026-12-16.0.'
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'Ensemble footprint identity unestablished: 5 Overture polygons (old 24cb05d4 merges
    several houses) vs 8-lot Corning Court Ensemble; sculpted ensemble held, footprint-fit 2/5, needs
    per-house split/rematch in latest Overture 2026-12-16.0.'
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — HELD ensemble footprint 486m2/20x36m merges multiple
    of 5 houses; one volume cannot represent ensemble, needs split/rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/91000043.py
model_file: models/oregon/jackson/models-by-gers/24cb05d4-1b20-43ef-9039-c8deaad4fa8d.gltf
index: models/oregon/jackson/index.yaml
---

# 91000043 — Corning Court Ensemble

5--16 Corning Ct., Medford, Jackson County, Oregon.

Status **held** — held: Ensemble footprint identity unestablished: 5 Overture polygons (old 24cb05d4 merges several houses) vs 8-lot Corning Court Ensemble; sculpted ensemble held, footprint-fit 2/5, needs per-house split/rematch in latest Overture 2026-12-16.0.. GERS `24cb05d4-1b20-43ef-9039-c8deaad4fa8d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000043.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Ensemble footprint identity unestablished: 5 Overture polygons (old 24cb05d4 merges several houses) vs 8-lot Corning Court Ensemble; sculpted ensemble held, footprint-fit 2/5, needs per-house split/rematch in latest Overture 2026-12-16.0.

## Gaps

- HELD footprint-fit 2/5: ensemble polygons do not delineate 8 houses

## Judge / review summary

Review verdicts: Verdict: HELD — HELD ensemble footprint 486m2/20x36m merges multiple of 5 houses; one volume cannot represent ensemble, needs split/rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000043 — Corning Court Ensemble, Medford**

Verdict: HELD — HELD ensemble footprint 486m2/20x36m merges multiple of 5 houses; one volume cannot represent ensemble, needs split/rematch
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: Corning Court ensemble 5 houses 1906-26 Colonial/Mission; modelled one gabled house with dormers/porch from photos
Model: eave 5.2 m, total 8.2 m, floors 2, roof gable, front azimuth 180, GERS 24cb05d4-1b20-43ef-9039-c8deaad4fa8d, footprint area 486 m2, queue height None, queue floors None, score 78.5. Bespoke features: porch_front(b,FRONT,0.8,2.0,3.2,5); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/91000043.py; models/oregon/by-gers/24cb05d4-1b20-43ef-9039-c8deaad4fa8d/model.gltf + metadata.json; render1, render2, 91000043-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (5-house ensemble merged footprint); gable pediment added to held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.
