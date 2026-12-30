---
nrhp_ref: '89000519'
nrhp_refs_all:
- '89000519'
name: Wells, William Bittle, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1515 SW. Clifton St.
gers_id: e06d6da7-d388-4542-bb45-37d73253f06a
status: finished
publishable: true
held_reason: null
lon: -122.6931462
lat: 45.5110196
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000519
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
source_script: pipeline/manual/89000519.py
model_file: models/oregon/multnomah/models-by-gers/e06d6da7-d388-4542-bb45-37d73253f06a.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000519 — Wells, William Bittle, House

1515 SW. Clifton St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e06d6da7-d388-4542-bb45-37d73253f06a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000519.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000519 — Wells, William Bittle, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 3st Arts&Crafts 58x72ft S-plan, clinker brick 1st, cedar shingle 2nd, medium gable wide eaves 5 gable dormers, brick porch/terraces south, bow+segmental-arch windows SW, central double chimneys; photos south+west

Model: bespoke `pipeline/manual/89000519.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 342 m2, GERS `e06d6da7-d388-4542-bb45-37d73253f06a`).
Eave 7.2 m, total 10.4 m, roof `hip_prism`.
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


Files: script `pipeline/manual/89000519.py`; packet `models/oregon/by-gers/e06d6da7-d388-4542-bb45-37d73253f06a/model.gltf` +
`metadata.json` (147232 bytes, sha256 034382a2841a2479…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: Section 7: medium-pitch gable with wide eaves and 5 gable dormers, not a hip slab; main roof rebuilt as footprint gable.

Regenerated from bespoke `pipeline/manual/89000519.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
