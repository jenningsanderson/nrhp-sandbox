---
nrhp_ref: 08001368
nrhp_refs_all:
- 08001368
name: Willakenzie Grange Hall
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 3055 Willakenzie Rd.
gers_id: b9388e12-85a3-45cf-b2e8-24a05d744010
status: finished
publishable: true
held_reason: null
lon: -123.063064975
lat: 44.0818152625
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001368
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
source_script: pipeline/manual/08001368.py
model_file: models/oregon/lane/models-by-gers/b9388e12-85a3-45cf-b2e8-24a05d744010.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.063064975
  lat: 44.0818152625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000006d52769f08c45ec09d2ff65e7c0a4640f4d088e30ac45ec0b471c45a7c0a4640775380de0ac45ec0c31db97f760a464090847d3b09c45ec0171c1483760a4640f0d46d9a08c45ec0acdbea83760a46408594449b08c45ec0a5bc5642770a46408594449b08c45ec0165e937f770a46406d52769f08c45ec09d2ff65e7c0a4640
  bbox:
  - -123.0631646
  - 44.0817413
  - -123.0630251
  - 44.0819205
  index_anchor_offset_m: 4.15
---

# 08001368 — Willakenzie Grange Hall

3055 Willakenzie Rd., Eugene, Lane County, Oregon.

Status **finished**. GERS `b9388e12-85a3-45cf-b2e8-24a05d744010`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001368.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08001368 — Willakenzie Grange Hall (Eugene)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text with embedded photos (Photos PDF not digitized). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st white shiplap Craftsman grange hall 64x32ft +kitchen/bath additions, front-gable asphalt roof bracketed eaves, south recessed porch, shingle sign band, east 8 windows, brick chimney north gable; photos embedded in Text (interior/fireplace viewed; Photos PDF not digitized)

Model: bespoke `pipeline/manual/08001368.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 220 m2, GERS `b9388e12-85a3-45cf-b2e8-24a05d744010`).
Eave 6.2 m, total 9.4 m, roof `gable_prism`.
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


Files: script `pipeline/manual/08001368.py`; packet `models/oregon/by-gers/b9388e12-85a3-45cf-b2e8-24a05d744010/model.gltf` +
`metadata.json` (110743 bytes, sha256 3c8aa5cdf3bffc6a…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: embedded exterior photos re-viewed: front-gable shiplap hall, recessed south porch, sign band and bracketed eaves read correctly; upper windows are on the gable ends, not floating (render2 painter artifact); no geometry change.

Regenerated from bespoke `pipeline/manual/08001368.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
