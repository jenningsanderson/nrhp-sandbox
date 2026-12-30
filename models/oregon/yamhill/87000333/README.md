---
nrhp_ref: '87000333'
nrhp_refs_all:
- '87000333'
name: Cain House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 208 Alder St.
gers_id: afeaa9cc-799f-4de0-9c18-d487d44d3f68
status: held
publishable: false
held_reason: Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent
  mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.
lon: -123.0739913
lat: 45.2201952
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000333
quality:
  verdict: held
  held_reason: Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent
    mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 2.8/5, not independently reviewed. Still held, see the reason above.'
sculpt: sculpt.py
model_file: models/oregon/yamhill/models-by-gers/afeaa9cc-799f-4de0-9c18-d487d44d3f68.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000333 — Cain House

208 Alder St., Dayton, Yamhill County, Oregon.

Status **held** — held: Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.. GERS `afeaa9cc-799f-4de0-9c18-d487d44d3f68`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint-oversize

## Gaps

- Footprint 207m2/12-19m edges vs nomination 26x32ft (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable
- Render iteration in REVIEW

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 2.8/5, not independently reviewed. Still held, see the reason above.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Yamhill | 208 Alder St., Dayton
Match: GERS afeaa9cc-799f-4de0-9c18-d487d44d3f68 (previous afeaa9cc-799f-4de0-9c18-d487d44d3f68) distanceM 26.4 areaM2 206.8 19.3x22.1m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current afeaa9cc ML 207m2 contains exact 208 Alder St but vs 77m2 cottage merges adjacent mass, no delineated T-plan lobe; NRHP point 26.4m 7ee7a9c8/12f4d3fb exact-address-near rejected neighbours similar oversize

Evidence: T-plan 1st 26x32ft tongue-groove gable boxed eaves hip porch 4 turned posts 3 bays
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000333.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000333.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/87000333-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3, 3, 3, 3.5, 1.5) mean 2.8. Footprint-fit >=2.5 required to publish.

### Gaps
- HELD footprint-fit 1.5/5 ML oversize merged

Result: held — Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.
