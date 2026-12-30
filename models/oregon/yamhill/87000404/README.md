---
nrhp_ref: '87000404'
nrhp_refs_all:
- '87000404'
name: Powell, Curtis W., House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 524 Ash St.
gers_id: c07e48de-3339-472d-a9c6-f8a4512d8a8e
status: finished
publishable: true
held_reason: null
lon: -123.08153142
lat: 45.22190634
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000404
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
source_script: pipeline/manual/87000404.py
model_file: models/oregon/yamhill/models-by-gers/c07e48de-3339-472d-a9c6-f8a4512d8a8e.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08153142
  lat: 45.22190634
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c07f4e9c37c55ec01acf5614659c4640552e54fe35c55ec013c42fab669c46407e5f121d38c55ec076638bee6a9c46408991cab939c55ec04dea1560699c4640c07f4e9c37c55ec01acf5614659c4640
  bbox:
  - -123.0816483
  - 45.2218347
  - -123.0814205
  - 45.2220133
  index_anchor_offset_m: 2.02
---

# 87000404 — Powell, Curtis W., House

524 Ash St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `c07e48de-3339-472d-a9c6-f8a4512d8a8e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000404.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000404 — Powell, Curtis W., House (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/87000404-Text.pdf`, `87000404-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1917 Bungalow 1st+attic 24x62ft, bellcast gable, shiplap lower stucco half-timber front gable, shed dormer NE, reentrant porch 3 Tuscan columns; photo half-timber gable porch

Model: bespoke `pipeline/manual/87000404.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 166 m2, GERS `c07e48de-3339-472d-a9c6-f8a4512d8a8e`).
Eave 3.8 m, total 6.8 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, halftimber, dormerShed.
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

Files: script `pipeline/manual/87000404.py`; packet `models/oregon/by-gers/c07e48de-3339-472d-a9c6-f8a4512d8a8e/model.gltf` +
`metadata.json` (112368 bytes, sha256 3a02952f6647…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000404-Text.pdf`), nomination photos viewed (`87000404-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 showed side elevation, half-timber front gable and reentrant porch invisible; azimuth corrected to front gable elevation, opening rows corrected to 1 main floor + attic. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
