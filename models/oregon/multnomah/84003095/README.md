---
nrhp_ref: '84003095'
nrhp_refs_all:
- '84003095'
name: West, Nathaniel, Buildings
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 711-727 SE Grand Ave.
gers_id: 46f7d69a-b65d-4730-94b7-bcb5963ae170
status: finished
publishable: true
held_reason: null
lon: -122.66100883333333
lat: 45.517510433333335
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003095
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
source_script: pipeline/manual/84003095.py
model_file: models/oregon/multnomah/models-by-gers/46f7d69a-b65d-4730-94b7-bcb5963ae170.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66100883333333
  lat: 45.517510433333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000008c53083f4caa5ec07c22f4d83bc246403250be454caa5ec0aaae8dc23fc24640492d944c4eaa5ec003b2d7bb3fc24640a1e2ee6250aa5ec05cb521b53fc24640c545a45c50aa5ec02f2988cb3bc246408c53083f4caa5ec07c22f4d83bc24640
  bbox:
  - -122.6611564
  - 45.5174498
  - -122.6609037
  - 45.5175708
  index_anchor_offset_m: 1.66
---

# 84003095 — West, Nathaniel, Buildings

711-727 SE Grand Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `46f7d69a-b65d-4730-94b7-bcb5963ae170`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003095.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003095 — West, Nathaniel, Buildings (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: two side-by-side brick commercial buildings 1892 Italianate +1896 Streetcar Era, 51x65ft main, corbelled pilasters/bays, belt course, recessed panels, storefront transoms; photo principal east facade both buildings

Model: bespoke `pipeline/manual/84003095.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 260 m2, GERS `46f7d69a-b65d-4730-94b7-bcb5963ae170`).
Eave 10.2 m, total 11.0 m, roof `flat`.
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


Files: script `pipeline/manual/84003095.py`; packet `models/oregon/by-gers/46f7d69a-b65d-4730-94b7-bcb5963ae170/model.gltf` +
`metadata.json` (266269 bytes, sha256 b6d6928341743bfb…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/84003095.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
