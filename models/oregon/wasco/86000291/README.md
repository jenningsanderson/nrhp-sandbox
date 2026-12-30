---
nrhp_ref: '86000291'
nrhp_refs_all:
- '86000291'
name: Bennett-Williams House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 608 W. Sixth St.
gers_id: 78738b31-b8ea-4e57-a56a-619e5ac6f65d
status: finished
publishable: true
held_reason: null
lon: -121.19309418
lat: 45.602539359999994
eave_height_m: 7.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000291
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
source_script: pipeline/manual/86000291.py
model_file: models/oregon/wasco/models-by-gers/78738b31-b8ea-4e57-a56a-619e5ac6f65d.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.19309418
  lat: 45.602539359999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000012e9c8db5b4c5ec0f40a557b22cd4640b21f73af5d4c5ec01a21f24c1ecd4640f5e9c2595b4c5ec074a03d4d1ccd46408b53ad85594c5ec04f8aa07b20cd464012e9c8db5b4c5ec0f40a557b22cd4640
  bbox:
  - -121.1932181
  - 45.6024262
  - -121.192964
  - 45.6026148
  index_anchor_offset_m: 2.1
---

# 86000291 — Bennett-Williams House

608 W. Sixth St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `78738b31-b8ea-4e57-a56a-619e5ac6f65d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000291.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000291 — Bennett-Williams House (The Dalles)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/86000291-Text.pdf`, `86000291-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1899 Queen Anne ~2.5st 50ft tall 38x53ft, intersecting gable/hip cedar shingles, NW corner turret open 2nd porch faceted roof finial, veranda north, shiplap/fishscale; aerial/photo massing

Model: bespoke `pipeline/manual/86000291.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 217 m2, GERS `78738b31-b8ea-4e57-a56a-619e5ac6f65d`).
Eave 7.6 m, total 13.5 m, roof `hip`, floors/opening rows 3.
Features written in script: tower, porch, pediment, chim.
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

Files: script `pipeline/manual/86000291.py`; packet `models/oregon/by-gers/78738b31-b8ea-4e57-a56a-619e5ac6f65d/model.gltf` +
`metadata.json` (152558 bytes, sha256 67857eedbafc…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/86000291-Text.pdf`), nomination photos viewed (`86000291-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: 3 full window rows overstated 2.5-storey house and NW turret/veranda were marginal; opening rows corrected to 2, porch widened, azimuth to north front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
