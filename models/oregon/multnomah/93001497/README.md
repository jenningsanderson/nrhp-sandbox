---
nrhp_ref: '93001497'
nrhp_refs_all:
- '93001497'
name: Yeon Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 522 SW. Fifth Ave.
gers_id: 3f846484-ff93-4ce8-9c38-beaad8fb9ff7
status: finished
publishable: true
held_reason: null
lon: -122.67681155
lat: 45.5196501375
eave_height_m: 60.0
total_height_m: 61.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001497.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001497.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001497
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
source_script: pipeline/manual/93001497.py
model_file: models/oregon/multnomah/models-by-gers/3f846484-ff93-4ce8-9c38-beaad8fb9ff7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67681155
  lat: 45.5196501375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000f5b5d37b4fab5ec04497811486c24640945c0f7052ab5ec02c4f7ba587c2464088ae55cc52ab5ec0f7f9394f86c246406479b2f652ab5ec03f085cb285c2464069d48dc154ab5ec0c518fd0d7fc246407e575fb84eab5ec0c1f16bda7bc24640df7f75664cab5ec02728ea7184c24640f5b5d37b4fab5ec04497811486c24640
  bbox:
  - -122.6770481
  - 45.5194047
  - -122.6765381
  - 45.5197646
  index_anchor_offset_m: 7.39
---

# 93001497 — Yeon Building

522 SW. Fifth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3f846484-ff93-4ce8-9c38-beaad8fb9ff7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001497.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001497 — Yeon Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 15st white glazed terra-cotta Commercial skyscraper 100x100ft U-plan, rusticated 2nd, smooth shaft widely separated sash medallions, giant-order cornice, 15th dentil course (original cornice removed 1938), fronts 5th west/Alder south; photos SW/south elevation

Model: bespoke `pipeline/manual/93001497.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 958 m2, GERS `3f846484-ff93-4ce8-9c38-beaad8fb9ff7`).
Eave 60.0 m, total 61.6 m, roof `flat`.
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


Files: script `pipeline/manual/93001497.py`; packet `models/oregon/by-gers/3f846484-ff93-4ce8-9c38-beaad8fb9ff7/model.gltf` +
`metadata.json` (1308466 bytes, sha256 f16917e5d7159e50…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/93001497.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
