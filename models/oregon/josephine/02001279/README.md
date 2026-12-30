---
nrhp_ref: 02001279
nrhp_refs_all:
- 02001279
name: Cornell, Albert B. and Mary, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 121 NE B St.
gers_id: 16710187-62b4-47d6-bb96-f517ca1e1b99
status: finished
publishable: true
held_reason: null
lon: -123.32444972
lat: 42.4425128
eave_height_m: 4.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001279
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
source_script: pipeline/manual/02001279.py
model_file: models/oregon/josephine/models-by-gers/16710187-62b4-47d6-bb96-f517ca1e1b99.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32444972
  lat: 42.4425128
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ddc6b0d4c4d45ec0a1095e3ea3384540c0401020c3d45ec01e45e746a23845402035dc36c2d45ec034057cc8a53845403dbb7cebc3d45ec0b7c9f2bfa6384540ddc6b0d4c4d45ec0a1095e3ea3384540
  bbox:
  - -123.3245136
  - 42.4424523
  - -123.3243539
  - 42.4425888
  index_anchor_offset_m: 1.57
---

# 02001279 — Cornell, Albert B. and Mary, House

121 NE B St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `16710187-62b4-47d6-bb96-f517ca1e1b99`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001279.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001279 — Cornell, Albert B. and Mary, House (Grants Pass)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/02001279-Text.pdf`, `02001279-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1925 Mission Revival 30x46ft stucco parapets all roofline nearly flat roof, arched stepped front parapet, covered entry porch arched openings stepped parapet, stucco chimney east; photo Mission parapet arched porch

Model: bespoke `pipeline/manual/02001279.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 117 m2, GERS `16710187-62b4-47d6-bb96-f517ca1e1b99`).
Eave 4.4 m, total 5.4 m, roof `flat`, floors/opening rows 1.
Features written in script: mission, archedporch, chim.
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

Files: script `pipeline/manual/02001279.py`; packet `models/oregon/by-gers/16710187-62b4-47d6-bb96-f517ca1e1b99/model.gltf` +
`metadata.json` (58377 bytes, sha256 cf8392e4c3c0…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/02001279-Text.pdf`), nomination photos viewed (`02001279-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 rear/side, stepped Mission parapet and arched entry porch invisible; azimuth corrected to north front, arched porch widened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
