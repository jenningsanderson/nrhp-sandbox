---
nrhp_ref: '93001564'
nrhp_refs_all:
- '93001564'
name: O'Donnell, E. J., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5535 SW. Hewett Blvd.
gers_id: c0d570af-c41e-4fd6-9425-a06087f6b370
status: finished
publishable: true
held_reason: null
lon: -122.7343526
lat: 45.5044588
eave_height_m: 4.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001564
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
source_script: pipeline/manual/93001564.py
model_file: models/oregon/multnomah/models-by-gers/c0d570af-c41e-4fd6-9425-a06087f6b370.gltf
index: models/oregon/multnomah/index.yaml
---

# 93001564 — O'Donnell, E. J., House

5535 SW. Hewett Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c0d570af-c41e-4fd6-9425-a06087f6b370`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001564.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001564 — O'Donnell, E. J., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/93001564-Text.pdf`, `93001564-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1940 English Cottage/French Country 1 level + basement garage, brick veneer front painted, board-batten rear, steep roof concrete tile, recessed porch heavy timber posts, casements; photo steep gable garage below

Model: bespoke `pipeline/manual/93001564.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 270 m2, GERS `c0d570af-c41e-4fd6-9425-a06087f6b370`).
Eave 4.2 m, total 8.2 m, roof `gable`, floors/opening rows 1.
Features written in script: porch, chim.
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

Files: script `pipeline/manual/93001564.py`; packet `models/oregon/by-gers/c0d570af-c41e-4fd6-9425-a06087f6b370/model.gltf` +
`metadata.json` (83852 bytes, sha256 60649ad6635b…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/93001564-Text.pdf`), nomination photos viewed (`93001564-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 long rear brick mass; brick-veneer front, recessed timber porch and steep tile roof were far side, azimuth corrected to front, porch widened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
