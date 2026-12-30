---
nrhp_ref: '99000945'
nrhp_refs_all:
- '99000945'
name: Abraham, Simon, Duplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 522-530 NE San Rafael
gers_id: 5821ce33-eb38-4bcd-8fb4-35ea9708a526
status: finished
publishable: true
held_reason: null
lon: -122.66002836666667
lat: 45.53688728888889
eave_height_m: 3.8
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000945.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000945.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000945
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
source_script: pipeline/manual/99000945.py
model_file: models/oregon/multnomah/models-by-gers/5821ce33-eb38-4bcd-8fb4-35ea9708a526.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66002836666667
  lat: 45.53688728888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000f2a8424d3eaa5ec036936fb6b9c44640b648da8d3eaa5ec0cb5246b7b9c4464093e524943eaa5ec0856a3986b6c446402e51627c3daa5ec09dac0782b6c44640cf31207b3daa5ec049c21957b7c4464040040b163daa5ec0b4024356b7c446409907550f3daa5ec023c621d1bac44640fec9294b3eaa5ec0a0432ad6bac44640f2a8424d3eaa5ec036936fb6b9c44640
  bbox:
  - -122.6600695
  - 45.5368197
  - -122.6599768
  - 45.5369518
  index_anchor_offset_m: 0.77
---

# 99000945 — Abraham, Simon, Duplex

522-530 NE San Rafael, Portland, Multnomah County, Oregon.

Status **finished**. GERS `5821ce33-eb38-4bcd-8fb4-35ea9708a526`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000945.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000945 — Abraham, Simon, Duplex (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/99000945-Text.pdf`, `99000945-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1890 duplex 1st steep hip main twin front gables entrances, polygonal cutaway bays under gables, recessed porches ends, shingle/weatherboard fishscale gables, rear shed addition; photo twin gables bays

Model: bespoke `pipeline/manual/99000945.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 94 m2, GERS `5821ce33-eb38-4bcd-8fb4-35ea9708a526`).
Eave 3.8 m, total 7.2 m, roof `hip`, floors/opening rows 1.
Features written in script: twingables, bay, porch.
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

Files: script `pipeline/manual/99000945.py`; packet `models/oregon/by-gers/5821ce33-eb38-4bcd-8fb4-35ea9708a526/model.gltf` +
`metadata.json` (56665 bytes, sha256 4c8c057168a6…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000945-Text.pdf`), nomination photos viewed (`99000945-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 narrow end elevation merged twin front gables/bays/porches; azimuth corrected to north front so twin gables read, porch widened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
