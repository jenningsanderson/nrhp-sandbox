---
nrhp_ref: '89000060'
nrhp_refs_all:
- '89000060'
name: Rosenfeld, Dr. James, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2125 SW Twenty-first Ave.
gers_id: 058522d9-bbd4-4b01-a6a7-27e9066862ea
status: finished
publishable: true
held_reason: null
lon: -122.69926458461539
lat: 45.511885815384616
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000060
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
source_script: pipeline/manual/89000060.py
model_file: models/oregon/multnomah/models-by-gers/058522d9-bbd4-4b01-a6a7-27e9066862ea.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69926458461539
  lat: 45.511885815384616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000003f9f1221bfac5ec0fcf8f0d187c14640e4a9fd8cc1ac5ec0844c8d2b89c14640a94995cdc1ac5ec0fc54151a88c14640a9609edfc1ac5ec03711a22188c14640312a04cdc2ac5ec0a549ce2e84c14640551d28a6c1ac5ec0e04d12a683c146400208c490c1ac5ec0ab20ab0084c14640802c4487c0ac5ec022e17b7f83c14640fdee67c2c0ac5ec03ae1ca7e82c14640c23577f4bfac5ec0700e322482c1464033ac3d47bfac5ec06fa69df584c146402d3185bdbfac5ec04b88033285c146403f9f1221bfac5ec0fcf8f0d187c14640
  bbox:
  - -122.6993897
  - 45.5117841
  - -122.6991656
  - 45.5119986
  index_anchor_offset_m: 3.52
---

# 89000060 — Rosenfeld, Dr. James, House

2125 SW Twenty-first Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `058522d9-bbd4-4b01-a6a7-27e9066862ea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000060.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000060 — Rosenfeld, Dr. James, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89000060-Text.pdf`, `89000060-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1922 English Cottage 2.5st L-plan roughcast stucco, steep hip/gable jerkinhead simulated thatch, dormers half-timber, prominent chimneys, Tudor arch entry; elevation drawing steep gables

Model: bespoke `pipeline/manual/89000060.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 244 m2, GERS `058522d9-bbd4-4b01-a6a7-27e9066862ea`).
Eave 6.8 m, total 11.0 m, roof `hip`, floors/opening rows 3.
Features written in script: dormers, chim, halftimber, arch.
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

Files: script `pipeline/manual/89000060.py`; packet `models/oregon/by-gers/058522d9-bbd4-4b01-a6a7-27e9066862ea/model.gltf` +
`metadata.json` (190284 bytes, sha256 3f3aa571d15c…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000060-Text.pdf`), nomination photos viewed (`89000060-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 showed plain rear with 3 window rows; steep hip/gable front, half-timber dormer and Tudor arch were far side, azimuth to east front and opening rows corrected to 2 main floors. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
