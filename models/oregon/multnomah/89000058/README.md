---
nrhp_ref: '89000058'
nrhp_refs_all:
- '89000058'
name: Wilcox Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 506 SW 6th Ave.
gers_id: eedcb2c3-904c-4d35-bdce-dd6a96c7ac95
status: finished
publishable: true
held_reason: null
lon: -122.6776196
lat: 45.52016238
eave_height_m: 48.0
total_height_m: 49.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000058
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
source_script: pipeline/manual/89000058.py
model_file: models/oregon/multnomah/models-by-gers/eedcb2c3-904c-4d35-bdce-dd6a96c7ac95.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6776196
  lat: 45.52016238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000036bfab2f5cab5ec02de8627891c2464025e428e55aab5ec0ad86c43d96c24640c295fd0461ab5ec0ffa6c17e99c24640d470804f62ab5ec013c836ba94c2464036bfab2f5cab5ec02de8627891c24640
  bbox:
  - -122.6778754
  - 45.5200644
  - -122.6774228
  - 45.5203093
  index_anchor_offset_m: 3.56
---

# 89000058 — Wilcox Building

506 SW 6th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `eedcb2c3-904c-4d35-bdce-dd6a96c7ac95`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000058.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000058 — Wilcox Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 12st white brick/terra-cotta Sullivan column composition, 2st glazed terra-cotta base, near-white brick shaft paired sash, terra-cotta capital/frieze + projecting cornice, fronts SW 6th west + Washington north; photos NW corner + west elevation

Model: bespoke `pipeline/manual/89000058.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 540 m2, GERS `eedcb2c3-904c-4d35-bdce-dd6a96c7ac95`).
Eave 48.0 m, total 49.6 m, roof `flat`.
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


Files: script `pipeline/manual/89000058.py`; packet `models/oregon/by-gers/eedcb2c3-904c-4d35-bdce-dd6a96c7ac95/model.gltf` +
`metadata.json` (1119154 bytes, sha256 b9825ed5089ad29a…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/89000058.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
