---
nrhp_ref: '92001326'
nrhp_refs_all:
- '92001326'
name: Potter, Miles B. and Eleanor, House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 4095 Belmont Dr.
gers_id: 939bb4b9-051e-4242-a348-31de5d5867e2
status: finished
publishable: true
held_reason: null
lon: -121.55851520000002
lat: 45.692227200000005
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001326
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
source_script: pipeline/manual/92001326.py
model_file: models/oregon/hood_river/models-by-gers/939bb4b9-051e-4242-a348-31de5d5867e2.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.55851520000002
  lat: 45.692227200000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a41ccc26c0635ec011e4a08499d84640ed647094bc635ec040683d7c99d846401de90c8cbc635ec086ac6ef59cd84640bb5e9a22c0635ec027a435069dd84640a41ccc26c0635ec011e4a08499d84640
  bbox:
  - -121.558603
  - 45.692184
  - -121.558383
  - 45.692292
  index_anchor_offset_m: 2.05
---

# 92001326 — Potter, Miles B. and Eleanor, House

4095 Belmont Dr., Hood River, Hood River County, Oregon.

Status **finished**. GERS `939bb4b9-051e-4242-a348-31de5d5867e2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001326.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001326 — Potter, Miles B. and Eleanor, House (Hood River)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/92001326-Text.pdf`, `92001326-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: c1885 Stick Style 2.5st L-plan ~36.5x57ft steep cross-gable, sunburst/stickwork, balcony, bay windows, shiplap, Eastlake porch spindlework; photo cross gable balcony

Model: bespoke `pipeline/manual/92001326.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 201 m2, GERS `939bb4b9-051e-4242-a348-31de5d5867e2`).
Eave 6.4 m, total 9.8 m, roof `gable`, floors/opening rows 3.
Features written in script: porch, balcony, bay, gablet.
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

Files: script `pipeline/manual/92001326.py`; packet `models/oregon/by-gers/939bb4b9-051e-4242-a348-31de5d5867e2/model.gltf` +
`metadata.json` (159978 bytes, sha256 985f657dfe81…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92001326-Text.pdf`), nomination photos viewed (`92001326-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating balcony slabs and blank gablet hid Stick cross-gable front; balconies reduced to single front balcony, gablet shrunk. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
