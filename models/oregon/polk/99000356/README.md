---
nrhp_ref: '99000356'
nrhp_refs_all:
- '99000356'
name: Harritt, Jesse and Julia, House
state: oregon
county: Polk
county_slug: polk
city: Salem
address: 2280 Wallace Rd. NW
gers_id: e958d961-8da3-4ab4-bc07-5a9cdecc29b0
status: finished
publishable: true
held_reason: null
lon: -123.05765717272726
lat: 44.96670386363636
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000356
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
source_script: pipeline/manual/99000356.py
model_file: models/oregon/polk/models-by-gers/e958d961-8da3-4ab4-bc07-5a9cdecc29b0.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.05765717272726
  lat: 44.96670386363636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000024acd73eaec35ec0dbb1c7fabc7b4640d093d7efaec35ec0b6bb07e8be7b4640a09339f1b0c35ec0e773ee76bd7b464075c93846b2c35ec0df1ad82ac17b46406e1a3625b4c35ec08046e9d2bf7b4640ec134031b2c35ec0fabc3d63ba7b4640e199d024b1c35ec0b2dc2d24bb7b46407c3084f7b0c35ec0e8db82a5ba7b46408e2be400b0c35ec029835957bb7b4640f37d271cb0c35ec07cddd8a2bb7b464024acd73eaec35ec0dbb1c7fabc7b4640
  bbox:
  - -123.0578702
  - 44.9666256
  - -123.0575101
  - 44.9668325
  index_anchor_offset_m: 9.27
---

# 99000356 — Harritt, Jesse and Julia, House

2280 Wallace Rd. NW, Salem, Polk County, Oregon.

Status **finished**. GERS `e958d961-8da3-4ab4-bc07-5a9cdecc29b0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000356.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000356 — Harritt, Jesse and Julia, House (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/99000356-Text.pdf`, `99000356-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: c1858 Classical Revival 2st frame horizontal siding, low-pitch pedimented gables, 6/6 sash, portico balustrade square columns, 1st rear/north additions; photo white portico house

Model: bespoke `pipeline/manual/99000356.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 297 m2, GERS `e958d961-8da3-4ab4-bc07-5a9cdecc29b0`).
Eave 6.6 m, total 9.0 m, roof `gable`, floors/opening rows 2.
Features written in script: columns, pediment, chim.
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

Files: script `pipeline/manual/99000356.py`; packet `models/oregon/by-gers/e958d961-8da3-4ab4-bc07-5a9cdecc29b0/model.gltf` +
`metadata.json` (150134 bytes, sha256 3a39c779b698…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000356-Text.pdf`), nomination photos viewed (`99000356-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 showed rear elevation, portico with balustrade/square columns invisible; azimuth corrected to principal front, columns widened to portico scale. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
