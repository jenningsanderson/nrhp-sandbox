---
nrhp_ref: '93000923'
nrhp_refs_all:
- '93000923'
name: Patton, Hamilton and Edith, House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 245 Valley View Dr.
gers_id: fd993b63-c8d7-417a-adb1-47d86a54ab5c
status: finished
publishable: true
held_reason: null
lon: -122.84308148571428
lat: 42.332486
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000923
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000923.py
model_file: models/oregon/jackson/models-by-gers/fd993b63-c8d7-417a-adb1-47d86a54ab5c.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.84308148571428
  lat: 42.332486
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000896a0025f4b55ec0b77bb94f8e2a4540bf219e36f4b55ec02c58f498922a4540ed855d6ff6b55ec03862d284922a45401df3f054f6b55ec059935d1f8c2a45409abb4c03f5b55ec07d0d1c2b8c2a454035971b0cf5b55ec0e7ff55478e2a4540896a0025f4b55ec0b77bb94f8e2a4540
  bbox:
  - -122.8431662
  - 42.3324012
  - -122.8430264
  - 42.3325988
  index_anchor_offset_m: 5.25
---

# 93000923 — Patton, Hamilton and Edith, House

245 Valley View Dr., Medford, Jackson County, Oregon.

Status **finished**. GERS `fd993b63-c8d7-417a-adb1-47d86a54ab5c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000923.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000923 — Patton, Hamilton and Edith, House (Medford)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Tudor/Arts&Crafts 60x30ft+20x20 attached garage in footprint, steep clay-tile gables N-S ridge + front cross gable, brick/stucco/shingle/half-timber, multi-pane casements; photo front gable

Model: bespoke `pipeline/manual/93000923.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 210 m2, GERS `fd993b63-c8d7-417a-adb1-47d86a54ab5c`).
Eave 6.6 m, total 10.0 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: clay-tile gable overhang wing floated past footprint; overhang reduced, ridge lowered. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/93000923.py`; packet `models/oregon/by-gers/fd993b63-c8d7-417a-adb1-47d86a54ab5c/model.gltf` +
`metadata.json` (109044 bytes, sha256 076dcc1318df…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: steep front cross-gable with half-timbering and brick first story missing under one clay-tile slope; cross-gable, half-timber front, brick lower band and tall chimney added.

Regenerated from bespoke `pipeline/manual/93000923.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
