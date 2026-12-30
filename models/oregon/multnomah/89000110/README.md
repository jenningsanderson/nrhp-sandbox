---
nrhp_ref: '89000110'
nrhp_refs_all:
- '89000110'
name: Polhemus, James S., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 135 SE 16th
gers_id: cbd17199-aafa-41ff-b24e-9f4a3aa5a08a
status: finished
publishable: true
held_reason: null
lon: -122.6498133
lat: 45.5216159
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000110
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
source_script: pipeline/manual/89000110.py
model_file: models/oregon/multnomah/models-by-gers/cbd17199-aafa-41ff-b24e-9f4a3aa5a08a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6498133
  lat: 45.5216159
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000019e1928895a95ec07d76c075c5c24640c41e7f0e98a95ec0bf373c73c5c246402f5fa80d98a95ec09c251296c2c24640b9c1508795a95ec0c6a4bf97c2c2464019e1928895a95ec07d76c075c5c24640
  bbox:
  - -122.6499058
  - 45.5215633
  - -122.6497515
  - 45.521651
  index_anchor_offset_m: 1.55
---

# 89000110 — Polhemus, James S., House

135 SE 16th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `cbd17199-aafa-41ff-b24e-9f4a3aa5a08a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000110.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000110 — Polhemus, James S., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89000110-Text.pdf`, `89000110-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: Queen Anne 1.5st hip + small gable/cross gables, shingle upper fishscale belt, shiplap lower, wrap porch NE turned posts, clipped corner bays, 2 chimneys; photo wrap porch/gables

Model: bespoke `pipeline/manual/89000110.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 117 m2, GERS `cbd17199-aafa-41ff-b24e-9f4a3aa5a08a`).
Eave 4.6 m, total 8.6 m, roof `hip`, floors/opening rows 2.
Features written in script: porch, chim, bay, gablet.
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

Files: script `pipeline/manual/89000110.py`; packet `models/oregon/by-gers/cbd17199-aafa-41ff-b24e-9f4a3aa5a08a/model.gltf` +
`metadata.json` (90474 bytes, sha256 947596b67882…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000110-Text.pdf`), nomination photos viewed (`89000110-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: oversize blank gablet slab hid hip/cross-gable roof and wrap porch; gablet shrunk to cross-gable scale, porch widened/deepened for NE wrap. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
