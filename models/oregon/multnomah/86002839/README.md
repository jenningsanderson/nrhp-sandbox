---
nrhp_ref: '86002839'
nrhp_refs_all:
- '86002839'
name: Wells Fargo Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 309 S.W. Sixth Ave.
gers_id: b0311ee2-fdc4-441d-9dc3-af617baf1bcb
status: finished
publishable: true
held_reason: null
lon: -122.67760729999999
lat: 45.521625416666666
eave_height_m: 47.8
total_height_m: 49.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002839.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002839.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002839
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
source_script: pipeline/manual/86002839.py
model_file: models/oregon/multnomah/models-by-gers/b0311ee2-fdc4-441d-9dc3-af617baf1bcb.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67760729999999
  lat: 45.521625416666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000007c03dda85fab5ec09e680d94cac24640bcd28d0b62ab5ec07fcae7cbc1c246406b0080ad5cab5ec05db8bdeebec246407e40fbec5bab5ec06f6b6688bec246403d714a8a59ab5ec0f949b54fc7c246407c03dda85fab5ec09e680d94cac24640
  bbox:
  - -122.6778592
  - 45.5214396
  - -122.6773401
  - 45.5218072
  index_anchor_offset_m: 0.64
---

# 86002839 — Wells Fargo Building

309 S.W. Sixth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b0311ee2-fdc4-441d-9dc3-af617baf1bcb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002839.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002839 — Wells Fargo Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 12st+basement Italian Renaissance steel/masonry, 100x100ft, polychrome terra-cotta, 2st 5-bay semicircular arcade E/N, buff brick shaft triple-window modules, 2st capital, copper cornice+parapet; photos SW historic

Model: bespoke `pipeline/manual/86002839.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 994 m2, GERS `b0311ee2-fdc4-441d-9dc3-af617baf1bcb`).
Eave 47.8 m, total 49.2 m, roof `flat_slab`.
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


Files: script `pipeline/manual/86002839.py`; packet `models/oregon/by-gers/b0311ee2-fdc4-441d-9dc3-af617baf1bcb/model.gltf` +
`metadata.json` (1855529 bytes, sha256 ab21f7b5f6c7c589…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: roof was a mis-yawed 32.5 m box smaller than the 100x100 ft footprint, rendering as a green pyramid cap; replaced with footprint flat roof + parapet to TOTAL (copper cornice band retained).

Regenerated from bespoke `pipeline/manual/86002839.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
