---
nrhp_ref: '05000516'
nrhp_refs_all:
- '05000516'
name: Woerner, Louis and Elizabeth, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2815 NE Alameda
gers_id: a140d844-0906-42ab-abdf-3b7bd8fdbbd8
status: finished
publishable: true
held_reason: null
lon: -122.63773181538461
lat: 45.55043044615385
eave_height_m: 7.5
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000516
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
source_script: pipeline/manual/05000516.py
model_file: models/oregon/multnomah/models-by-gers/a140d844-0906-42ab-abdf-3b7bd8fdbbd8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63773181538461
  lat: 45.55043044615385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000ace694dbd1a85ec023f8df4a76c6464005fe4badd2a85ec0ee320dd473c6464071e5ec9dd1a85ec018cc5f2173c646405f0432e0d1a85ec04e6f905a72c646402a221ee4d0a85ec0314278b471c6464072755b7dd0a85ec024a82be972c6464090381a76cea85ec08412c19371c6464073afdd87cda85ec0716d4d5f74c64640fbbac271cfa85ec0b2cc6ca175c64640138a6313cfa85ec034bff5bc76c646401ebc1bb0d0a85ec09337c0cc77c64640ca8c124fd1a85ec02fa699ee75c64640ace694dbd1a85ec023f8df4a76c64640
  bbox:
  - -122.6378587
  - 45.5503411
  - -122.6375446
  - 45.550531
  index_anchor_offset_m: 1.95
---

# 05000516 — Woerner, Louis and Elizabeth, House

2815 NE Alameda, Portland, Multnomah County, Oregon.

Status **finished**. GERS `a140d844-0906-42ab-abdf-3b7bd8fdbbd8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000516.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000516 — Woerner, Louis and Elizabeth, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2.5st Arts&Crafts white stucco, central hipped roof telescoping steep gables south front, 2st polygonal bay leaded windows, gabled entrance porch wood columns, Palladian windows, massive brick chimney peak; photos front/south

Model: bespoke `pipeline/manual/05000516.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 284 m2, GERS `a140d844-0906-42ab-abdf-3b7bd8fdbbd8`).
Eave 7.5 m, total 11.4 m, roof `hip_prism`.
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


Files: script `pipeline/manual/05000516.py`; packet `models/oregon/by-gers/a140d844-0906-42ab-abdf-3b7bd8fdbbd8/model.gltf` +
`metadata.json` (129811 bytes, sha256 39af4d00e120ad3c…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: central hipped roof was a mis-yawed slab behind the telescoping south gables; rebuilt footprint-following hip.

Regenerated from bespoke `pipeline/manual/05000516.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
