---
nrhp_ref: '88001245'
nrhp_refs_all:
- '88001245'
name: Wortman, H. C., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1111 SW Vista Ave.
gers_id: 99cdba9f-d026-4d2d-99fc-c3509b550812
status: finished
publishable: true
held_reason: null
lon: -122.69861261999999
lat: 45.520318100000004
eave_height_m: 7.1
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001245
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
source_script: pipeline/manual/88001245.py
model_file: models/oregon/multnomah/models-by-gers/99cdba9f-d026-4d2d-99fc-c3509b550812.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69861261999999
  lat: 45.520318100000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000670c7382b6ac5ec05f590e9997c246400395f1efb3ac5ec0ca99379897c24640393586efb3ac5ec0878494449bc24640fd755daeb4ac5ec0878494449bc24640fd755daeb4ac5ec051572d9f9bc246401428bdcab5ac5ec051572d9f9bc246401428bdcab5ac5ec01c1659219bc246409dc31094b6ac5ec0b1d52f229bc246409dc31094b6ac5ec0c29c45949bc24640d80638ceb7ac5ec0575c1c959bc24640a266a3ceb7ac5ec023b1ee6998c24640d8f2caf5b6ac5ec023b1ee6998c24640d8f2caf5b6ac5ec07d2a02f797c24640670c7382b6ac5ec07d2a02f797c24640670c7382b6ac5ec05f590e9997c24640
  bbox:
  - -122.6987187
  - 45.5202513
  - -122.6984824
  - 45.5203742
  index_anchor_offset_m: 0.95
---

# 88001245 — Wortman, H. C., House

1111 SW Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `99cdba9f-d026-4d2d-99fc-c3509b550812`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001245.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001245 — Wortman, H. C., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2.5st Queen Anne cut stone 1st/fishscale shingle 2nd flared, steep 12/12 cross gable dominant east front, inset porch eyebrow dormer, cant bay ashlar, half-timber north bay, chimneys; photos NE/SE context

Model: bespoke `pipeline/manual/88001245.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 227 m2, GERS `99cdba9f-d026-4d2d-99fc-c3509b550812`).
Eave 7.1 m, total 11.0 m, roof `gable_prism`.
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


Files: script `pipeline/manual/88001245.py`; packet `models/oregon/by-gers/99cdba9f-d026-4d2d-99fc-c3509b550812/model.gltf` +
`metadata.json` (111775 bytes, sha256 4ffcf331880dd127…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: steep cross-gable, stone/shingle flare and cant bay read correctly; no geometry change.

Regenerated from bespoke `pipeline/manual/88001245.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
