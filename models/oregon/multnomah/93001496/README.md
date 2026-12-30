---
nrhp_ref: '93001496'
nrhp_refs_all:
- '93001496'
name: Salmon, W. S., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 923 SE. Thirteenth Ave.
gers_id: 69329ce2-9bf2-4fc5-8797-68292cc2de86
status: finished
publishable: true
held_reason: null
lon: -122.65291188
lat: 45.51607696
eave_height_m: 7.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001496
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
source_script: pipeline/manual/93001496.py
model_file: models/oregon/multnomah/models-by-gers/69329ce2-9bf2-4fc5-8797-68292cc2de86.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65291188
  lat: 45.51607696
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000063ac808ccaa95ec034ae6eab0fc246408c2b2e8ecaa95ec04c3e2c8a0dc246409a588572c7a95ec0cfc023850dc2464070d9d770c7a95ec0b73066a60fc2464063ac808ccaa95ec034ae6eab0fc24640
  bbox:
  - -122.652988
  - 45.5160376
  - -122.6527979
  - 45.5161032
  index_anchor_offset_m: 1.65
---

# 93001496 — Salmon, W. S., House

923 SE. Thirteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `69329ce2-9bf2-4fc5-8797-68292cc2de86`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001496.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001496 — Salmon, W. S., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st+attic Queen Anne weatherboard/shingle, deeply pitched cross-gable roof N/S + west projection, projecting S/E bays, imbricated siding, formal east facade turret spire; photo eastern elevation

Model: bespoke `pipeline/manual/93001496.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 107 m2, GERS `69329ce2-9bf2-4fc5-8797-68292cc2de86`).
Eave 7.0 m, total 12.0 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: turret hidden inside roof mass, cross-gable shallow; turret moved to front corner, ridge raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/93001496.py`; packet `models/oregon/by-gers/69329ce2-9bf2-4fc5-8797-68292cc2de86/model.gltf` +
`metadata.json` (82091 bytes, sha256 cae2b0a0c5fa…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: formal east facade turret/spire was hidden behind roof and cross-gables absent; front-corner turret, cross-gablet, bay and columned porch added.

Regenerated from bespoke `pipeline/manual/93001496.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
