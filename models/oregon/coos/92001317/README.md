---
nrhp_ref: '92001317'
nrhp_refs_all:
- '92001317'
name: Cary, Leo J., House
state: oregon
county: Coos
county_slug: coos
city: Coquille
address: 572 E. First St.
gers_id: 96845816-857b-4e82-894a-04cd1a38d109
status: finished
publishable: true
held_reason: null
lon: -124.18301747999999
lat: 43.17507692
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001317
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001317.py
model_file: models/oregon/coos/models-by-gers/96845816-857b-4e82-894a-04cd1a38d109.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.18301747999999
  lat: 43.17507692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000090b6966eb70b5fc02b9034136796454091ed7c3fb50b5fc02b9034136796454091ed7c3fb50b5fc0c34252b06b96454090b6966eb70b5fc0c34252b06b96454090b6966eb70b5fc02b90341367964540
  bbox:
  - -124.1830708
  - 43.1750206
  - -124.1829375
  - 43.1751614
  index_anchor_offset_m: 1.9
---

# 92001317 — Cary, Leo J., House

572 E. First St., Coquille, Coos County, Oregon.

Status **finished**. GERS `96845816-857b-4e82-894a-04cd1a38d109`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001317.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001317 — Cary, Leo J., House (Coquille)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st American Foursquare Craftsman, horizontal lap siding, hipped roof 4 hipped dormers deep eaves exposed rafters, full-width porch battered posts cast-stone bases, faces south; photo front/side

Model: bespoke `pipeline/manual/92001317.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 169 m2, GERS `96845816-857b-4e82-894a-04cd1a38d109`).
Eave 7.0 m, total 10.4 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: south porch faced away, hip too shallow vs photo; camera SE 3/4, ridge raised, dormers raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/92001317.py`; packet `models/oregon/by-gers/96845816-857b-4e82-894a-04cd1a38d109/model.gltf` +
`metadata.json` (92589 bytes, sha256 db817ab56218…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: four hipped dormers were two buried boxes and full porch had no battered posts; enlarged dormers, battered-post porch with solid rail and dining bay added.

Regenerated from bespoke `pipeline/manual/92001317.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
