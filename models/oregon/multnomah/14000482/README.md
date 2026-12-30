---
nrhp_ref: '14000482'
nrhp_refs_all:
- '14000482'
name: Woodlark Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 813-817 SW. Alder St.
gers_id: a06bc78b-e0a2-49d1-93f3-b2bbecb53501
status: finished
publishable: true
held_reason: null
lon: -122.68046844999999
lat: 45.520567883333335
eave_height_m: 36.8
total_height_m: 38.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000482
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
source_script: pipeline/manual/14000482.py
model_file: models/oregon/multnomah/models-by-gers/a06bc78b-e0a2-49d1-93f3-b2bbecb53501.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68046844999999
  lat: 45.520567883333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000891d328a8aab5ec0e7ddfd96a5c246401dd198a48dab5ec03f092241a7c246400a8be5f18fab5ec0ea3d95d39ec24640ac014a438dab5ec0afb552639dc24640ac7713d78cab5ec0921271299dc24640891d328a8aab5ec0e7ddfd96a5c24640
  bbox:
  - -122.6806607
  - 45.5204212
  - -122.6803308
  - 45.5207292
  index_anchor_offset_m: 2.27
---

# 14000482 — Woodlark Building

813-817 SW. Alder St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a06bc78b-e0a2-49d1-93f3-b2bbecb53501`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000482.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14000482 — Woodlark Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text with embedded photos (Photos PDF not digitized). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 9st 50x100ft cream face brick/terra-cotta 3-part base-mezzanine/shaft/arched top floor, belt cornice, pilaster bays paired windows, dentil cornice entablature, arched terra-cotta SE entry; embedded photos in Text (Photos PDF not digitized) ext/entry viewed

Model: bespoke `pipeline/manual/14000482.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 485 m2, GERS `a06bc78b-e0a2-49d1-93f3-b2bbecb53501`).
Eave 36.8 m, total 38.2 m, roof `flat`.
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


Files: script `pipeline/manual/14000482.py`; packet `models/oregon/by-gers/a06bc78b-e0a2-49d1-93f3-b2bbecb53501/model.gltf` +
`metadata.json` (706252 bytes, sha256 ec23479ac84c16d9…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/14000482.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
