---
nrhp_ref: '87000408'
nrhp_refs_all:
- '87000408'
name: Stuart, Dr., House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 103 Ferry St.
gers_id: 9c27efbc-2ff9-427e-8c2d-5f0d40835cb3
status: held
publishable: false
held_reason: Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings;
  footprint-fit 1.5/5, held pending split/redraw.
lon: -123.0731612
lat: 45.2216848
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000408
quality:
  verdict: held
  held_reason: Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings;
    footprint-fit 1.5/5, held pending split/redraw.
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 2.8/5, not independently reviewed. Still held, see the reason above.'
sculpt: sculpt.py
model_file: models/oregon/yamhill/models-by-gers/9c27efbc-2ff9-427e-8c2d-5f0d40835cb3.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000408 — Stuart, Dr., House

103 Ferry St., Dayton, Yamhill County, Oregon.

Status **held** — held: Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings; footprint-fit 1.5/5, held pending split/redraw.. GERS `9c27efbc-2ff9-427e-8c2d-5f0d40835cb3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 179m2 bbox19x18m vs nomination 25x34ft (79m2) L-plan house; merges additions/outbuildings, needs rematch

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 2.8/5, not independently reviewed. Still held, see the reason above.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Yamhill | 103 Ferry St., Dayton
Match: GERS 9c27efbc-2ff9-427e-8c2d-5f0d40835cb3 (previous 9c27efbc-2ff9-427e-8c2d-5f0d40835cb3) distanceM 11.5 areaM2 178.6 19.1x17.9m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 9c27efbc ML irregular 179m2 vs 79m2 L-plan house, exact 103 Ferry St 6m outside; merges additions/outbuildings no delineated lobe 1df2abeb/eb61596f exact-address-near rejected neighbours larger

Evidence: L-plan 2st shiplap gable boxed eaves 1/1 sash shed porch chamfered posts 25x34ft
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000408.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000408.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/87000408-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3, 3, 3, 3.5, 1.5) mean 2.8. Footprint-fit >=2.5 required to publish.

### Gaps
- HELD footprint-fit 1.5/5 ML oversize merged

Result: held — Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings; footprint-fit 1.5/5, held pending split/redraw.
