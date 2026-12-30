---
nrhp_ref: '90000827'
nrhp_refs_all:
- '90000827'
name: Heimrich--Seufert House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 303 E. Tenth St.
gers_id: fd2e8de4-f6e2-4576-be78-bddd0abce34a
status: finished
publishable: true
held_reason: null
lon: -121.18609919999999
lat: 45.5967104
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000827.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000827.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000827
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
source_script: pipeline/manual/90000827.py
model_file: models/oregon/wasco/models-by-gers/fd2e8de4-f6e2-4576-be78-bddd0abce34a.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.18609919999999
  lat: 45.5967104
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d5b0df13eb4b5ec0228ac91b60cc46402aa73d25e74b5ec0dc114e0b5ecc4640aeb9a3ffe54b5ec04be9995e62cc4640418177f2e94b5ec0c1e5b16664cc4640d5b0df13eb4b5ec0228ac91b60cc4640
  bbox:
  - -121.186223
  - 45.59662
  - -121.185913
  - 45.596814
  index_anchor_offset_m: 2.55
---

# 90000827 — Heimrich--Seufert House

303 E. Tenth St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `fd2e8de4-f6e2-4576-be78-bddd0abce34a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000827.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000827 — Heimrich--Seufert House (The Dalles)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/90000827-Text.pdf`, `90000827-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: Tudor brick 2st 58x44ft steep cross gables end gables + dormer, red brick cast stone false half-timber stucco, tall narrow grouped windows, chimney pots; photo brick Tudor gables arches

Model: bespoke `pipeline/manual/90000827.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 312 m2, GERS `fd2e8de4-f6e2-4576-be78-bddd0abce34a`).
Eave 6.6 m, total 10.8 m, roof `gable`, floors/opening rows 2.
Features written in script: halftimber, dormers, chim, arch.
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

Files: script `pipeline/manual/90000827.py`; packet `models/oregon/by-gers/fd2e8de4-f6e2-4576-be78-bddd0abce34a/model.gltf` +
`metadata.json` (134511 bytes, sha256 91075452394a…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000827-Text.pdf`), nomination photos viewed (`90000827-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 side/rear brick mass, twin end gables, dormer and 5-arch loggia invisible and half-timber band floated across brick; azimuth to south principal facade, half-timber band removed (gable tops only), arch loggia enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
