---
nrhp_ref: '90000281'
nrhp_refs_all:
- '90000281'
name: Cusick, Dr. William A., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 415 Lincoln St. S.
gers_id: 1c7ae2df-b2d8-423d-ac98-74f807020f03
status: finished
publishable: true
held_reason: null
lon: -123.0491245909091
lat: 44.9255963
eave_height_m: 9.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000281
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
source_script: pipeline/manual/90000281.py
model_file: models/oregon/marion/models-by-gers/1c7ae2df-b2d8-423d-ac98-74f807020f03.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.0491245909091
  lat: 44.9255963
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000990f087426c35ec02100dd3c7a76464034ebd67c26c35ec099c6e52e787646405ecf7c7324c35ec0630f481d787646401d0e017624c35ec0044fc69d777646409b4c26b822c35ec08dd6ac8e777646404232d3ac22c35ec0508479347a7646407745950623c35ec0a482d4377a7646402a4c29f922c35ec0fb79ae4a7d76464069fe98d626c35ec03d693c6c7d764640815770e426c35ec074fe37407a764640990f087426c35ec02100dd3c7a764640
  bbox:
  - -123.0492488
  - 44.9255236
  - -123.0489914
  - 44.9257026
  index_anchor_offset_m: 6.19
---

# 90000281 — Cusick, Dr. William A., House

415 Lincoln St. S., Salem, Marion County, Oregon.

Status **finished**. GERS `1c7ae2df-b2d8-423d-ac98-74f807020f03`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000281.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000281 — Cusick, Dr. William A., House (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/90000281-Text.pdf`, `90000281-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: Colonial Revival 3st square plan hip roof 5 pedimented dormers, flat balustraded peak, verandas E+S Doric piers concrete veranda 3 sides, lapped cedar; photo curved veranda/hip dormers

Model: bespoke `pipeline/manual/90000281.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 342 m2, GERS `1c7ae2df-b2d8-423d-ac98-74f807020f03`).
Eave 9.2 m, total 12.4 m, roof `hip`, floors/opening rows 3.
Features written in script: porch, dormers, columns, bay.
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

Files: script `pipeline/manual/90000281.py`; packet `models/oregon/by-gers/1c7ae2df-b2d8-423d-ac98-74f807020f03/model.gltf` +
`metadata.json` (216714 bytes, sha256 3bc583c29828…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000281-Text.pdf`), nomination photos viewed (`90000281-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: duplicate porch+full-height columns made veranda read as colonnade and 3 dormers crowded front slope; removed duplicate columns_front (veranda piers are porch), dormers corrected to one pedimented dormer per slope on front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
