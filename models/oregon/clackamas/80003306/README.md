---
nrhp_ref: '80003306'
nrhp_refs_all:
- '80003306'
name: Latourette, Charles David, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 503 High St.
gers_id: cf90c295-b836-4e81-99f4-55c5ccb36f09
status: finished
publishable: true
held_reason: null
lon: -122.60841753333332
lat: 45.35610397777778
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003306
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
source_script: pipeline/manual/80003306.py
model_file: models/oregon/clackamas/models-by-gers/cf90c295-b836-4e81-99f4-55c5ccb36f09.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60841753333332
  lat: 45.35610397777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000f06f2b18f0a65ec0d23a055493ad46403e9a4583efa65ec0ae8cfcb094ad46406e3887c6eea65ec0b990a22996ad46408b06dfeaefa65ec07da0cb8a97ad464079af5a99f0a65ec0a605d44098ad46402b68ffa8f2a65ec055d1692794ad4640852c66dff0a65ec026f7e05a92ad464008f7144af0a65ec02062838593ad4640f06f2b18f0a65ec0d23a055493ad4640
  bbox:
  - -122.6085608
  - 45.3560289
  - -122.6083237
  - 45.3562089
  index_anchor_offset_m: 2.44
---

# 80003306 — Latourette, Charles David, House

503 High St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `cf90c295-b836-4e81-99f4-55c5ccb36f09`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003306.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003306 — Latourette, Charles David, House (Oregon City)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st 56x38.5ft mansard roof gable projections each elevation, south front hip porch iron supports, shingled spandrel panels, bracketed Stick gables, slant bays; photo south side c1900

Model: bespoke `pipeline/manual/80003306.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 186 m2, GERS `cf90c295-b836-4e81-99f4-55c5ccb36f09`).
Eave 6.2 m, total 9.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: mansard read as hip slab, dormers buried; ridge raised, dormers enlarged. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003306.py`; packet `models/oregon/by-gers/cf90c295-b836-4e81-99f4-55c5ccb36f09/model.gltf` +
`metadata.json` (104327 bytes, sha256 d6d88d629874…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: mansard roof with gable projections read as a plain hip; steep mansard overlay, front/side gablets, enlarged dormers and iron-support porch added.

Regenerated from bespoke `pipeline/manual/80003306.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
