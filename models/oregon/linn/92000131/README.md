---
nrhp_ref: '92000131'
nrhp_refs_all:
- '92000131'
name: Wigle, Jacob and Maranda K., Farmstead
state: oregon
county: Linn
county_slug: linn
city: Brownsville
address: 1119 Kirk Ave.
gers_id: 4960d266-e8e6-479b-98d2-80802d61625a
status: finished
publishable: true
held_reason: null
lon: -122.96723432857142
lat: 44.39290507142857
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000131
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/92000131.py
model_file: models/oregon/linn/models-by-gers/4960d266-e8e6-479b-98d2-80802d61625a.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.96723432857142
  lat: 44.39290507142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000aee7b523e6bd5ec0a9b1ce424c32464042b85dc3e7bd5ec09da7f0564c32464048d455cbe7bd5ec0e6cfb7054b3246403cf88903e8bd5ec0a40e3c084b32464071af2715e8bd5ec064874215483246401f5be03ce6bd5ec0b1529cfe47324640aee7b523e6bd5ec0a9b1ce424c324640
  bbox:
  - -122.9672902
  - 44.3928221
  - -122.9671716
  - 44.3929547
  index_anchor_offset_m: 3.92
---

# 92000131 — Wigle, Jacob and Maranda K., Farmstead

1119 Kirk Ave., Brownsville, Linn County, Oregon.

Status **finished**. GERS `4960d266-e8e6-479b-98d2-80802d61625a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000131.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000131 — Wigle, Jacob and Maranda K., Farmstead (Brownsville)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/92000131-Text.pdf`, `92000131-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: Queen Anne-Eastlake cross-gable, east 2st stair wing, full-width south porch pedimented sunburst, 6 turned supports, V-rustic siding, patterned shingle gable half-timber; photo porch/cross gable

Model: bespoke `pipeline/manual/92000131.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 125 m2, GERS `4960d266-e8e6-479b-98d2-80802d61625a`).
Eave 6.0 m, total 9.2 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, pediment, chim, gablet.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/92000131.py`; packet `models/oregon/by-gers/4960d266-e8e6-479b-98d2-80802d61625a/model.gltf` +
`metadata.json` (89054 bytes, sha256 80e554d43176…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92000131-Text.pdf`), nomination photos viewed (`92000131-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: cross-gable/east stair wing missing and porch pediment invisible in render2; added front gablet as cross-gable mass, porch pediment retained, azimuth to south front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
