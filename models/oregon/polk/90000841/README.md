---
nrhp_ref: '90000841'
nrhp_refs_all:
- '90000841'
name: West Salem City Hall, Old
state: oregon
county: Polk
county_slug: polk
city: Salem
address: 1320 Edgewater St. NW.
gers_id: 63bb41fe-ab25-4bda-b1aa-e6f3d5d400cd
status: finished
publishable: true
held_reason: null
lon: -123.06037826666667
lat: 44.93949826666667
eave_height_m: 7.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000841.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000841.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000841
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000841.py
model_file: models/oregon/polk/models-by-gers/63bb41fe-ab25-4bda-b1aa-e6f3d5d400cd.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.06037826666667
  lat: 44.93949826666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000004ed36707dcc35ec0fca6b0524178464024c7e75fdcc35ec0790a140c427846402557563fdbc35ec05500e720437846407880272ddcc35ec018c858124578464004711e4ee0c35ec05c81d71d41784640768bc058dfc35ec08c81751c3f784640dcfa44f9ddc35ec04459ae6d407846407763e6a7ddc35ec03f6e64c33f7846404ed36707dcc35ec0fca6b05241784640
  bbox:
  - -123.0605655
  - 44.939426
  - -123.0602568
  - 44.9396079
  index_anchor_offset_m: 3.75
---

# 90000841 — West Salem City Hall, Old

1320 Edgewater St. NW., Salem, Polk County, Oregon.

Status **finished**. GERS `63bb41fe-ab25-4bda-b1aa-e6f3d5d400cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000841.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000841 — West Salem City Hall, Old (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st+basement red brick 28x78ft PWA city hall, parapet hiding low asphalt roof, front pilasters 5 symmetrical bays cast-concrete caps, north main entrance; photos north front + north/west

Model: bespoke `pipeline/manual/90000841.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 221 m2, GERS `63bb41fe-ab25-4bda-b1aa-e6f3d5d400cd`).
Eave 7.2 m, total 7.9 m, roof `flat`.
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


Files: script `pipeline/manual/90000841.py`; packet `models/oregon/by-gers/63bb41fe-ab25-4bda-b1aa-e6f3d5d400cd/model.gltf` +
`metadata.json` (99285 bytes, sha256 59e458175420894a…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/90000841.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
