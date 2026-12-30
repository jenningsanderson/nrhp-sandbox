---
nrhp_ref: '84000131'
nrhp_refs_all:
- '84000131'
name: Shone-Charley House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 305 N. Grape St.
gers_id: 5a00693c-e38e-40c7-96bf-b8214bfaf21d
status: finished
publishable: true
held_reason: null
lon: -122.87779960769231
lat: 42.32751452307692
eave_height_m: 4.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000131
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84000131.py
model_file: models/oregon/jackson/models-by-gers/5a00693c-e38e-40c7-96bf-b8214bfaf21d.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87779960769231
  lat: 42.32751452307692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000d6c974432eb85ec08ea8f523ea2945409cffb2d62bb85ec03ab8cf85ec2945403d81b0532cb85ec069acfd9ded29454001f335702cb85ec02d4c95deed29454007825bd22cb85ec0805e5dbaee29454041c2e6d22eb85ec0ab590cc3ec294540d653abaf2eb85ec004013274ec2945402f9c10df2eb85ec00ad80e46ec294540b999c0632eb85ec02ee23b31eb29454018fe1d9b2eb85ec0f9fc8bfbea2945402a3bfda02eb85ec0e7bfacf5ea294540a140e9552eb85ec0a013e74dea294540d6c974432eb85ec08ea8f523ea294540
  bbox:
  - -122.8778608
  - 42.3274579
  - -122.8776757
  - 42.3275979
  index_anchor_offset_m: 2.7
---

# 84000131 — Shone-Charley House

305 N. Grape St., Medford, Jackson County, Oregon.

Status **finished**. GERS `5a00693c-e38e-40c7-96bf-b8214bfaf21d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000131.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000131 — Shone-Charley House (Medford)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne/Eastlake 1898, 1st rectangular steep hip roof gable ends N/S + east gable projection, lower hip kitchen wing/porch west, horizontal/vertical wood panels Eastlake ornament dentils, brick foundation, 2 front doors, porch onion dome lost 1920s, ridge cresting finials originally. Photos historic/SE/NE gables bay porch

Model: bespoke `pipeline/manual/84000131.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 122 m2, GERS `5a00693c-e38e-40c7-96bf-b8214bfaf21d`).
Eave 4.6 m, total 8.0 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip scaled 0.92 and east dormer reseated higher.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/84000131.py`; packet `models/oregon/by-gers/5a00693c-e38e-40c7-96bf-b8214bfaf21d/model.gltf` +
`metadata.json` (56786 bytes, sha256 f0555389391ed285…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/84000131.py`: east gable projection and front porch were weak under the hip slab; added gablet, columned porch and bay. Regenerated; render3 viewed (render3). Verdict: Publishable.
