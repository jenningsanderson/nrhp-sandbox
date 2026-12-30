---
nrhp_ref: '89000081'
nrhp_refs_all:
- '89000081'
name: Mohle, Wilhelmina, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 734 SE 34th
gers_id: dee2ab83-6a31-41a6-8e65-2e0c8553ee09
status: finished
publishable: true
held_reason: null
lon: -122.62926511999999
lat: 45.517322179999994
eave_height_m: 7.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000081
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
source_script: pipeline/manual/89000081.py
model_file: models/oregon/multnomah/models-by-gers/dee2ab83-6a31-41a6-8e65-2e0c8553ee09.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62926511999999
  lat: 45.517322179999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000078465b9544a85ec0ef456a9038c246408289e4d047a85ec00183499638c246407668fdd247a85ec0d8f5662f36c246406c25749744a85ec05b785e2a36c2464078465b9544a85ec0ef456a9038c24640
  bbox:
  - -122.6293838
  - 45.517278
  - -122.629186
  - 45.5173519
  index_anchor_offset_m: 1.74
---

# 89000081 — Mohle, Wilhelmina, House

734 SE 34th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `dee2ab83-6a31-41a6-8e65-2e0c8553ee09`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000081.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000081 — Mohle, Wilhelmina, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89000081-Text.pdf`, `89000081-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: Queen Anne 2.5st hip + 3 cross gables over 2st polygonal bays, wrap porch NW flat roof balustrade, shiplap/shingle bands fishscale, Palladian gable windows; photo hip gables bays porch

Model: bespoke `pipeline/manual/89000081.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 125 m2, GERS `dee2ab83-6a31-41a6-8e65-2e0c8553ee09`).
Eave 7.0 m, total 11.4 m, roof `hip`, floors/opening rows 3.
Features written in script: porch, bay, chim, gablet, belt.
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

Files: script `pipeline/manual/89000081.py`; packet `models/oregon/by-gers/dee2ab83-6a31-41a6-8e65-2e0c8553ee09/model.gltf` +
`metadata.json` (138334 bytes, sha256 534eb04bd661…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000081-Text.pdf`), nomination photos viewed (`89000081-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: 3 window rows and blank gablet hid 2.5-storey hip/cross-gable bays and wrap porch; rows corrected to 2, gablet shrunk, porch widened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
