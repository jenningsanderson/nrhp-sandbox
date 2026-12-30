---
nrhp_ref: 04000878
nrhp_refs_all:
- 04000878
name: Reed--Wells House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2168 NE Multnomah St.
gers_id: 8604dfab-afb9-458e-ae1d-20e32a86c3e7
status: finished
publishable: true
held_reason: null
lon: -122.64335784
lat: 45.531255120000004
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000878.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000878.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000878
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
source_script: pipeline/manual/04000878.py
model_file: models/oregon/multnomah/models-by-gers/8604dfab-afb9-458e-ae1d-20e32a86c3e7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64335784
  lat: 45.531255120000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000ae2589ca2ba95ec0fafa100a00c44640f0fd0dda2ba95ec0111d024702c44640b3b112f32ca95ec052de7d4402c44640e951a7f22ca95ec06a9615d401c44640dcce63392ea95ec01798bad001c44640f41032352ea95ec05a379490fec346402a4135142da95ec019761893fec3464096815e132da95ec007af0221fec34640a8209ad42ba95ec05aad5d24fec34640ae2589ca2ba95ec0fafa100a00c44640
  bbox:
  - -122.6434463
  - 45.5311929
  - -122.6432978
  - 45.5313195
  index_anchor_offset_m: 2.81
---

# 04000878 — Reed--Wells House

2168 NE Multnomah St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8604dfab-afb9-458e-ae1d-20e32a86c3e7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000878.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**04000878 — Reed--Wells House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/04000878-Text.pdf`, `04000878-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1905 Queen Anne Vernacular, 2st ~30x34ft, clapboard + shingled gable ends, shallow-pitch gable, low sweep over front porch, shallow front bay + west bay; photo front gable/bay/porch

Model: bespoke `pipeline/manual/04000878.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 143 m2, GERS `8604dfab-afb9-458e-ae1d-20e32a86c3e7`).
Eave 6.4 m, total 9.0 m, roof `gable`, floors/opening rows 2.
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

Files: script `pipeline/manual/04000878.py`; packet `models/oregon/by-gers/8604dfab-afb9-458e-ae1d-20e32a86c3e7/model.gltf` +
`metadata.json` (94941 bytes, sha256 c5446875d922…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/04000878-Text.pdf`), nomination photos viewed (`04000878-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: front porch was a narrow strip and cut-away front bay read as flat windows; widened offset porch (cols/depth) and enlarged 2-storey front bay, render azimuth to north front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
