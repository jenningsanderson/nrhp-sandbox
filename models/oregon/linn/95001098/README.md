---
nrhp_ref: '95001098'
nrhp_refs_all:
- '95001098'
name: Z.C.B.J. Tolstoj Lodge No. 224
state: oregon
county: Linn
county_slug: linn
city: Scio
address: 37091 Richardson Gap Rd.
gers_id: dd3c7328-3e66-480c-a61c-067ddceb71b3
status: held
publishable: false
held_reason: Footprint 454m2 = 84x38ft lodge (297m2) + 20ft east carport merged into one polygon; walls
  extrude carport strip to full 2st eave, needs rematch/split
lon: -122.8039692
lat: 44.6602434
eave_height_m: 7.3
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001098
quality:
  verdict: held
  held_reason: Footprint 454m2 = 84x38ft lodge (297m2) + 20ft east carport merged into one polygon; walls
    extrude carport strip to full 2st eave, needs rematch/split
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint merges lodge with east carport addition
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: HELD after
    independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/95001098.py
model_file: models/oregon/linn/models-by-gers/dd3c7328-3e66-480c-a61c-067ddceb71b3.gltf
index: models/oregon/linn/index.yaml
---

# 95001098 — Z.C.B.J. Tolstoj Lodge No. 224

37091 Richardson Gap Rd., Scio, Linn County, Oregon.

Status **held** — held: Footprint 454m2 = 84x38ft lodge (297m2) + 20ft east carport merged into one polygon; walls extrude carport strip to full 2st eave, needs rematch/split. GERS `dd3c7328-3e66-480c-a61c-067ddceb71b3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001098.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint merges lodge with east carport addition

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: HELD after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**95001098 — Z.C.B.J. Tolstoj Lodge No. 224 (Scio)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st Colonial Revival vernacular lodge 84x38ft shiplap, bellcast hip metal roof ridge N-S, centered cross gable north front Palladian windows, modillions belt course watertable, paired front windows, east carport; photos SE front + east carport side

Model: bespoke `pipeline/manual/95001098.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 457 m2, GERS `dd3c7328-3e66-480c-a61c-067ddceb71b3`).
Eave 7.3 m, total 10.4 m, roof `hip_prism`.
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


Files: script `pipeline/manual/95001098.py`; packet `models/oregon/by-gers/dd3c7328-3e66-480c-a61c-067ddceb71b3/model.gltf` +
`metadata.json` (113991 bytes, sha256 dee4c5c854915994…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 454m2 = 84x38ft lodge (297m2) + 20ft east carport merged into one polygon; walls extrude carport strip to full 2st eave, needs rematch/split.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: DEMOTED publishable->held: Section 7 dimensions 84x38 ft plus a 20-ft east carport; footprint 454 m2 matches 84x58 ft lodge+carport merged, and the model extrudes the carport strip to the full 2-story eave. Needs rematch/split before publishing.

Regenerated from bespoke `pipeline/manual/95001098.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
