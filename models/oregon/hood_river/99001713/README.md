---
nrhp_ref: '99001713'
nrhp_refs_all:
- '99001713'
name: Butler Bank
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 301 Oak Ave.
gers_id: 495c2ab9-a0f8-42c8-9989-bc9777235529
status: finished
publishable: true
held_reason: null
lon: -121.51354810000001
lat: 45.70863832
eave_height_m: 8.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001713.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001713.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001713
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
source_script: pipeline/manual/99001713.py
model_file: models/oregon/hood_river/models-by-gers/495c2ab9-a0f8-42c8-9989-bc9777235529.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51354810000001
  lat: 45.70863832
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000e80423e5dd605ec006859c52b9da464034547bc7df605ec030044a54b9da4640283394c9df605ec046bb65e2b1da46404c9649c3df605ec0e10f9ab8b0da46407d6b71d7dc605ec0b790ecb6b0da4640832b4597dc605ec0c9cdcbbcb0da4640b9cbd996dc605ec0abdcfa9fb2da4640ee51c94add605ec0abdcfa9fb2da46408f328749dd605ec006859c52b9da4640e80423e5dd605ec006859c52b9da4640
  bbox:
  - -121.5136589
  - 45.7085179
  - -121.5134637
  - 45.7087808
  index_anchor_offset_m: 5.17
---

# 99001713 — Butler Bank

301 Oak Ave., Hood River, Hood River County, Oregon.

Status **finished**. GERS `495c2ab9-a0f8-42c8-9989-bc9777235529`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99001713.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99001713 — Butler Bank (Hood River)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Egyptian Revival bank 1924 Doyle, 2st+mezzanine 40x94ft+10x22 east extension, flat built-up roof, sandstone facing N/E coursed, stucco rear, cavetto cornice winged corners, massive fluted columns north entrance, straight-top openings no trim, tall windows. Photos north/east stone entrance columns

Model: bespoke `pipeline/manual/99001713.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 367 m2, GERS `495c2ab9-a0f8-42c8-9989-bc9777235529`).
Eave 8.6 m, total 9.2 m, roof `flat_roof`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: roof form/centering, feature placement, chimney/dormer seating, band/porch proportions checked against photos and adjusted.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/99001713.py`; packet `models/oregon/by-gers/495c2ab9-a0f8-42c8-9989-bc9777235529/model.gltf` +
`metadata.json` (127389 bytes, sha256 7bd1dec09ab7df2f…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/99001713.py`: cavetto cornice/winged corners were a plain band and flat roof hollow at parapet; widened cavetto, added winged corner blocks and ear-clipped roof cap. Regenerated; render3 viewed (render3). Verdict: Publishable.
