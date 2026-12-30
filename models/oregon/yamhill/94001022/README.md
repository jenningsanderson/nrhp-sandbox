---
nrhp_ref: '94001022'
nrhp_refs_all:
- '94001022'
name: Spaulding, Charles K., House
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 717 E. Sheridan St.
gers_id: b2a90fa6-d5ed-4e12-bde8-23bd93b17234
status: finished
publishable: true
held_reason: null
lon: -122.971991
lat: 45.3022304
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001022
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
source_script: pipeline/manual/94001022.py
model_file: models/oregon/yamhill/models-by-gers/b2a90fa6-d5ed-4e12-bde8-23bd93b17234.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -122.971991
  lat: 45.3022304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000000395f1ef33be5ec016dba4a2b1a6464049f3c7b436be5ec058ca32c4b1a646408be255d636be5ec09c89e942aca646402d42b11534be5ec05b9a5b21aca646400395f1ef33be5ec016dba4a2b1a64640
  bbox:
  - -122.972097
  - 45.302128
  - -122.97192
  - 45.3023
  index_anchor_offset_m: 2.28
---

# 94001022 — Spaulding, Charles K., House

717 E. Sheridan St., Newberg, Yamhill County, Oregon.

Status **finished**. GERS `b2a90fa6-d5ed-4e12-bde8-23bd93b17234`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001022.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94001022 — Spaulding, Charles K., House (Newberg)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/94001022-Text.pdf`, `94001022-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: Queen Anne 2.5st, seven gables, six bay windows, fishscale/hexagon shingles, weatherboard, front porch turret end removed 1936, brick foundation; photo tall gabled bay/porch

Model: bespoke `pipeline/manual/94001022.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 247 m2, GERS `b2a90fa6-d5ed-4e12-bde8-23bd93b17234`).
Eave 6.8 m, total 10.6 m, roof `gable`, floors/opening rows 3.
Features written in script: porch, bay, chim, gablet.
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

Files: script `pipeline/manual/94001022.py`; packet `models/oregon/by-gers/b2a90fa6-d5ed-4e12-bde8-23bd93b17234/model.gltf` +
`metadata.json` (165683 bytes, sha256 0cbebec8a021…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/94001022-Text.pdf`), nomination photos viewed (`94001022-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: blank gablet slab and thin porch hid tall Queen Anne front/bays; gablet shrunk, porch deepened with columns, bay enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
