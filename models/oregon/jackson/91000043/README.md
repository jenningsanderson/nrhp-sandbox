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
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 2.7/5, not independently reviewed. Still held, see the reason above.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/24cb05d4-1b20-43ef-9039-c8deaad4fa8d.gltf
index: models/oregon/jackson/index.yaml
---

# 91000043 — Corning Court Ensemble

5--16 Corning Ct., Medford, Jackson County, Oregon.

Status **held** — held: Ensemble footprint identity unestablished: 5 Overture polygons (old 24cb05d4 merges several houses) vs 8-lot Corning Court Ensemble; sculpted ensemble held, footprint-fit 2/5, needs per-house split/rematch in latest Overture 2026-12-16.0.. GERS `24cb05d4-1b20-43ef-9039-c8deaad4fa8d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

Ensemble footprint identity unestablished: 5 Overture polygons (old 24cb05d4 merges several houses) vs 8-lot Corning Court Ensemble; sculpted ensemble held, footprint-fit 2/5, needs per-house split/rematch in latest Overture 2026-12-16.0.

## Gaps

- HELD footprint-fit 2/5: ensemble polygons do not delineate 8 houses

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 2.7/5, not independently reviewed. Still held, see the reason above.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: held GERS 24cb05d4-1b20-43ef-9039-c8deaad4fa8d (all modelled GERS ['24cb05d4-1b20-43ef-9039-c8deaad4fa8d', '59837076-1ee8-4c63-96d6-53f9c721e687', 'ae5528f4-7cb2-452b-99d0-25863e21534c', '08ee4d3c-05cf-4e4e-bb53-2202a3eeb473', '893c3005-5344-4abd-97f6-c1720535e113']) assumptive, old GERS 24cb05d4-1b20-43ef-9039-c8deaad4fa8d
Rejection/reassignment/lobe evidence:
- ENSEMBLE attempt old 24cb05d4 + 11/6/15/16 Corning polygons
- 8-lot/house identity vs 5 polygons; old polygon merges several houses, per-house identity unestablished

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000043.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000043.pdf (cache conflation/oregon-jackson-marion/cache/91000043-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: Planned ensemble 8 lots Colonial Revival/Bungalow/English Cottage/Mission weatherboard/shingle/stucco

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3 openingsBays=3 features=2.5 materials=3 footprintFit=2 mean=2.7. Footprint-fit >=2.5 required to publish.

### Gaps
- HELD footprint-fit 2/5: ensemble polygons do not delineate 8 houses

Result: held models/oregon/jackson/models-by-gers/24cb05d4-1b20-43ef-9039-c8deaad4fa8d.gltf bytes=210837 sha256=3c8573f8bfb71f5c2dec7e005891afa56bd54acde291cb59ba3ba5ac5cfaad90 — Ensemble footprint identity unestablished: 5 Overture polygons (old 24cb05d4 merges several houses) vs 8-lot Corning Court Ensemble; sculpted ensemble held, footprint-fit 2/5, needs per-house split/rematch in latest Overture 2026-12-16.0.
