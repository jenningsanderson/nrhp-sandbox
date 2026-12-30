---
nrhp_ref: '74001676'
nrhp_refs_all:
- '74001676'
name: Barclay, Dr. Forbes, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 719 Center St.
gers_id: 2466be03-9c89-42f4-b5f6-84928e60044d
status: finished
publishable: true
held_reason: null
lon: -122.60557592
lat: 45.35756394
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001676.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001676.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001676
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
source_script: pipeline/manual/74001676.py
model_file: models/oregon/clackamas/models-by-gers/2466be03-9c89-42f4-b5f6-84928e60044d.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60557592
  lat: 45.35756394
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005517f032c3a65ec08a3e1f65c4ad464086a460d7c0a65ec0204ce548c2ad464039245a97bfa65ec03c2b0e0cc5ad46400897e9f2c1a65ec0115e7127c7ad46405517f032c3a65ec08a3e1f65c4ad4640
  bbox:
  - -122.605664
  - 45.3574916
  - -122.6054438
  - 45.3576402
  index_anchor_offset_m: 1.74
---

# 74001676 — Barclay, Dr. Forbes, House

719 Center St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `2466be03-9c89-42f4-b5f6-84928e60044d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001676.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001676 — Barclay, Dr. Forbes, House (Oregon City)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: frame house front SE central door sidelights/transom 2 windows each side, medium-pitch gable extending unbroken over front/rear porches, 2 brick chimneys third points rear slope, restored original appearance; photos SW side + SE front porch

Model: bespoke `pipeline/manual/74001676.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 148 m2, GERS `2466be03-9c89-42f4-b5f6-84928e60044d`).
Eave 5.4 m, total 8.8 m, roof `gable_prism`.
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


Files: script `pipeline/manual/74001676.py`; packet `models/oregon/by-gers/2466be03-9c89-42f4-b5f6-84928e60044d/model.gltf` +
`metadata.json` (87114 bytes, sha256 64683d016b15dd12…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: medium gable unbroken over front/rear porches and paired brick chimneys read correctly; no geometry change.

Regenerated from bespoke `pipeline/manual/74001676.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
