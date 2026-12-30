---
nrhp_ref: '87000360'
nrhp_refs_all:
- '87000360'
name: Harrington House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 212 Mill St.
gers_id: 347331cb-93b2-4f81-8d1d-90a16004990e
status: finished
publishable: true
held_reason: null
lon: -123.0735191142857
lat: 45.21942644285714
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000360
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
source_script: pipeline/manual/87000360.py
model_file: models/oregon/yamhill/models-by-gers/347331cb-93b2-4f81-8d1d-90a16004990e.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.0735191142857
  lat: 45.21942644285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 010300000001000000070000005d3c17a1b3c45ec006b58421179c46405c227255b4c45ec005532866189c4640310d1e01b7c45ec05a8b0574159c46408b5bbba3b5c45ec05045e0fe129c4640b0f5566eb3c45ec0484e266e159c46402121ca17b4c45ec054f6a79e169c46405d3c17a1b3c45ec006b58421179c4640
  bbox:
  - -123.0736697
  - 45.2193297
  - -123.0734516
  - 45.2194946
  index_anchor_offset_m: 2.83
---

# 87000360 — Harrington House

212 Mill St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `347331cb-93b2-4f81-8d1d-90a16004990e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000360.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000360 — Harrington House (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/87000360-Text.pdf`, `87000360-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1st+attic rectangular 34x28ft shiplap steep gable boxed eaves, wrap porch 7 boxed posts, 4/4 sash, rear garage attached; photo steep gable porch

Model: bespoke `pipeline/manual/87000360.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 158 m2, GERS `347331cb-93b2-4f81-8d1d-90a16004990e`).
Eave 3.6 m, total 6.6 m, roof `gable`, floors/opening rows 2.
Features written in script: porch.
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

Files: script `pipeline/manual/87000360.py`; packet `models/oregon/by-gers/347331cb-93b2-4f81-8d1d-90a16004990e/model.gltf` +
`metadata.json` (96117 bytes, sha256 e482760d06b6…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000360-Text.pdf`), nomination photos viewed (`87000360-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: 2 full window rows and blank steep roof hid 1-storey+attic house and wrap porch; opening rows corrected to 1, azimuth to front porch elevation. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
