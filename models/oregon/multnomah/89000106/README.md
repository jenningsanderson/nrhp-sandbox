---
nrhp_ref: '89000106'
nrhp_refs_all:
- '89000106'
name: Raymond, Jessie M., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2944 SE Taylor
gers_id: 643b3ef2-3702-4632-a3db-e172854fa332
status: finished
publishable: true
held_reason: null
lon: -122.63513096
lat: 45.51481322
eave_height_m: 6.2
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000106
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
source_script: pipeline/manual/89000106.py
model_file: models/oregon/multnomah/models-by-gers/643b3ef2-3702-4632-a3db-e172854fa332.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63513096
  lat: 45.51481322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000008d4a45bea6a85ec0019e59b7e6c146404b89c9c0a6a85ec00981a66fe3c1464082bc68d9a4a85ec04a42226de3c14640c37de4d6a4a85ec0ae9ffeb3e6c146408d4a45bea6a85ec0019e59b7e6c14640
  bbox:
  - -122.6351778
  - 45.514753
  - -122.635061
  - 45.5148534
  index_anchor_offset_m: 1.43
---

# 89000106 — Raymond, Jessie M., House

2944 SE Taylor, Portland, Multnomah County, Oregon.

Status **finished**. GERS `643b3ef2-3702-4632-a3db-e172854fa332`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000106.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000106 — Raymond, Jessie M., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89000106-Text.pdf`, `89000106-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1907 Craftsman Foursquare 2.5st ~35ft square, bellcast hip, hipped dormers N+E, wrap porch Ionic on stone piers, shingle upper/lap lower, brick chimney; photo porch/hip

Model: bespoke `pipeline/manual/89000106.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 101 m2, GERS `643b3ef2-3702-4632-a3db-e172854fa332`).
Eave 6.2 m, total 9.1 m, roof `hip`, floors/opening rows 2.
Features written in script: porch, dormers, chim, bay.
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

Files: script `pipeline/manual/89000106.py`; packet `models/oregon/by-gers/643b3ef2-3702-4632-a3db-e172854fa332/model.gltf` +
`metadata.json` (82868 bytes, sha256 c0a98dbc1772…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000106-Text.pdf`), nomination photos viewed (`89000106-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: two dormers were placed on front slope; Sec7/photo show one hipped dormer on north front (second on east), corrected to one, wrap porch deepened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
