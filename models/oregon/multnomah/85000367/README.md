---
nrhp_ref: '85000367'
nrhp_refs_all:
- '85000367'
name: View Point Inn
state: oregon
county: Multnomah
county_slug: multnomah
city: Corbett
address: 40301 NE Larch Mountain Rd.
gers_id: f8abac03-a7ef-4a9e-88a5-019a35717673
status: finished
publishable: true
held_reason: null
lon: -122.248598
lat: 45.532954
eave_height_m: 4.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000367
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
source_script: pipeline/manual/85000367.py
model_file: models/oregon/multnomah/models-by-gers/f8abac03-a7ef-4a9e-88a5-019a35717673.gltf
index: models/oregon/multnomah/index.yaml
---

# 85000367 — View Point Inn

40301 NE Larch Mountain Rd., Corbett, Multnomah County, Oregon.

Status **finished**. GERS `f8abac03-a7ef-4a9e-88a5-019a35717673`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000367.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000367 — View Point Inn (Corbett)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/85000367-Text.pdf`, `85000367-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1924 View Point Inn Arts/Tudor white shingle half-timber boards, main 62x30ft prominent gable bellcast, 3 west gabled dormers, 10ft verandah 5 bays, gabled wings, brick chimney pots; photo dormers/verandah halftimber

Model: bespoke `pipeline/manual/85000367.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 409 m2, GERS `f8abac03-a7ef-4a9e-88a5-019a35717673`).
Eave 4.4 m, total 9.4 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, dormers, halftimber, chim.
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

Files: script `pipeline/manual/85000367.py`; packet `models/oregon/by-gers/f8abac03-a7ef-4a9e-88a5-019a35717673/model.gltf` +
`metadata.json` (178649 bytes, sha256 c4a22c6557ec…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/85000367-Text.pdf`), nomination photos viewed (`85000367-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 showed rear/garage side, 3 west gabled dormers and 10ft verandah invisible; azimuth corrected to west primary facade, porch deepened to verandah scale. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
