---
nrhp_ref: '88000079'
nrhp_refs_all:
- '88000079'
name: Druhot, Alice, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1903 SW Cable St.
gers_id: a7c3b2da-b78f-4a56-bca2-4baeed4b1142
status: finished
publishable: true
held_reason: null
lon: -122.69501976153846
lat: 45.514391492307695
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000079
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
source_script: pipeline/manual/88000079.py
model_file: models/oregon/multnomah/models-by-gers/a7c3b2da-b78f-4a56-bca2-4baeed4b1142.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69501976153846
  lat: 45.514391492307695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000020cf2edf7aac5ec0eb30708ad8c14640a379008b7cac5ec091419369d9c14640554fe61f7dac5ec0c7180e3ad7c1464038b23c597bac5ec03f4fa84cd6c14640a3096f6a7bac5ec0106fe70cd6c1464020144a157bac5ec03fc571e0d5c14640098d60e37aac5ec07a67599cd6c146403e5b07077bac5ec045decdaed6c1464038cce1a47aac5ec0a9e5bd20d8c14640df9a85877aac5ec03ea59421d8c14640b504cf737aac5ec06880666bd8c146400f924fd97aac5ec008a63fa0d8c1464020cf2edf7aac5ec0eb30708ad8c14640
  bbox:
  - -122.695137
  - 45.5143395
  - -122.6949739
  - 45.5144474
  index_anchor_offset_m: 3.26
---

# 88000079 — Druhot, Alice, House

1903 SW Cable St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a7c3b2da-b78f-4a56-bca2-4baeed4b1142`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000079.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000079 — Druhot, Alice, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/88000079-Text.pdf`, `88000079-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1891 Italian Villa castellated 3st flat roof small square 30.75x23.75ft, 3 square corner turrets, shiplap, round-top sash, front/rear porches; photo arched windows/porch tower

Model: bespoke `pipeline/manual/88000079.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 83 m2, GERS `a7c3b2da-b78f-4a56-bca2-4baeed4b1142`).
Eave 8.6 m, total 9.4 m, roof `flat`, floors/opening rows 3.
Features written in script: turrets, archwin, porch.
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

Files: script `pipeline/manual/88000079.py`; packet `models/oregon/by-gers/a7c3b2da-b78f-4a56-bca2-4baeed4b1142/model.gltf` +
`metadata.json` (183161 bytes, sha256 acad0f806ef2…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/88000079-Text.pdf`), nomination photos viewed (`88000079-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: square corner turrets and front porch were on far side in render2; azimuth corrected to east front, turrets raised above parapet. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
