---
nrhp_ref: '99000065'
nrhp_refs_all:
- '99000065'
name: Wilson--South House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2772 NW Calumet Terrace
gers_id: b26cf544-e606-4fa8-9367-0e357803b832
status: finished
publishable: true
held_reason: null
lon: -122.70902193157896
lat: 45.5246887
eave_height_m: 4.9
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000065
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
source_script: pipeline/manual/99000065.py
model_file: models/oregon/multnomah/models-by-gers/b26cf544-e606-4fa8-9367-0e357803b832.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70902193157896
  lat: 45.5246887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000c9fc48b65fad5ec0fd3ed29629c346403a7073cf5fad5ec06e0e21f829c346408d9944bd60ad5ec0dff714a529c346407b8a77db60ad5ec002a0e5d429c34640b1581eff60ad5ec04a9462ec29c34640e038df3e61ad5ec0bbd97ae129c346406f0ad05b61ad5ec07aeaecbf29c3464045a22b6c61ad5ec0687ffb9529c34640c21f347161ad5ec0ebd3e06c29c346401c237e6a61ad5ec0326c393c29c3464074f27dcc62ad5ec0aa2c0abb28c3464015600e7162ad5ec0e66498c926c3464016dc0f7860ad5ec069cdea7827c3464093420f6b60ad5ec0d4b1ef2f27c346407c90af4e5fad5ec069fbfc9c27c34640055db1755fad5ec07419486128c34640a69c2ff65ead5ec0aafef79628c3464023484a1f5fad5ec0c7e358cd29c34640c9fc48b65fad5ec0fd3ed29629c34640
  bbox:
  - -122.7091552
  - 45.5246212
  - -122.708921
  - 45.5247183
  index_anchor_offset_m: 3.9
---

# 99000065 — Wilson--South House

2772 NW Calumet Terrace, Portland, Multnomah County, Oregon.

Status **finished**. GERS `b26cf544-e606-4fa8-9367-0e357803b832`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000065 — Wilson--South House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 1.5st Norman Farmhouse stucco+cedar shakes, steep hipped roofs slate-simulating shingles, conical-roof tower front center, brick porches, 2st bay, central brick chimney pots, garage west eyebrow hip; photos front north tower/garage

Model: bespoke `pipeline/manual/99000065.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 128 m2, GERS `b26cf544-e606-4fa8-9367-0e357803b832`).
Eave 4.9 m, total 8.8 m, roof `hip_prism`.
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


Files: script `pipeline/manual/99000065.py`; packet `models/oregon/by-gers/b26cf544-e606-4fa8-9367-0e357803b832/model.gltf` +
`metadata.json` (64249 bytes, sha256 b25384c2e327fd65…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: steep hipped roof slab overshot the stucco/shake house; rebuilt footprint-following hip, conical tower retained.

Regenerated from bespoke `pipeline/manual/99000065.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
