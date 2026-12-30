---
nrhp_ref: '75001593'
nrhp_refs_all:
- '75001593'
name: Waller Hall, Willamette University
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 900 State St.
gers_id: 1857c013-a4e2-4616-8acf-17517d2d8fe2
status: finished
publishable: true
held_reason: null
lon: -123.03106811875
lat: 44.937174150000004
eave_height_m: 15.0
total_height_m: 26.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001593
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
source_script: pipeline/manual/75001593.py
model_file: models/oregon/marion/models-by-gers/1857c013-a4e2-4616-8acf-17517d2d8fe2.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03106811875
  lat: 44.937174150000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001000000031d28bdafdc15ec037e8a628f277464020e0ff7dfcc15ec04f441a70f1774640cc576e0efcc15ec084239232f37746403e2df5e2fac15ec007ee409df2774640680b6366fac15ec089f43691f47746401583d1f6f9c15ec0e14d6d5ff67746407a2e9d20fbc15ec0118a52e7f67746409e071caefac15ec0bcb3d194f8774640ef6fd05efdc15ec00346f2f0f9774640fb03e5b6fdc15ec06987646df87746403c4cfbe6fec15ec033b62110f9774640d7b1005cffc15ec0f9a3a833f77746407d4ff6e0ffc15ec0062a8826f57746402aca00abfec15ec05f75898ff47746403c91161dffc15ec03cd3f0d2f277464031d28bdafdc15ec037e8a628f2774640
  bbox:
  - -123.0312426
  - 44.9370556
  - -123.0308816
  - 44.9373151
  index_anchor_offset_m: 1.57
---

# 75001593 — Waller Hall, Willamette University

900 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `1857c013-a4e2-4616-8acf-17517d2d8fe2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001593.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**75001593 — Waller Hall, Willamette University (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: Greek-cross brick 84x44ft each arm, eaves 50ft, basement+3st, 3-bay pedimented gable wings, Doric entrance porches N/E/W, paired round-head tympanum windows, rebuilt original roof+lantern/dome; photos 1868 NW (original cupola) + later tower (superseded)

Model: bespoke `pipeline/manual/75001593.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 511 m2, GERS `1857c013-a4e2-4616-8acf-17517d2d8fe2`).
Eave 15.0 m, total 26.5 m, roof `none`.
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


Files: script `pipeline/manual/75001593.py`; packet `models/oregon/by-gers/1857c013-a4e2-4616-8acf-17517d2d8fe2/model.gltf` +
`metadata.json` (340667 bytes, sha256 5eeb6d54274c1e45…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: lantern/dome read as a plain cone spike; narrowed the cap and added a finial drum so it reads as the rebuilt lantern over the Greek-cross roof.

Regenerated from bespoke `pipeline/manual/75001593.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
