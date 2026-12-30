---
nrhp_ref: '90001599'
nrhp_refs_all:
- '90001599'
name: Loomis, Robert and Mabel, House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 1100 State St.
gers_id: 92c300a5-684d-45c1-bc8d-bdc0394d787a
status: finished
publishable: true
held_reason: null
lon: -121.52306572727274
lat: 45.70827818181818
eave_height_m: 6.3
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001599
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001599.py
model_file: models/oregon/hood_river/models-by-gers/92c300a5-684d-45c1-bc8d-bdc0394d787a.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.52306572727274
  lat: 45.70827818181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000feedb25f77615ec00874266daada46400ed76a0f7b615ec038f8c264aada4640f7949c137b615ec055dd239babda464085ed27637c615ec08461c092abda46409d2ff65e7c615ec0c8ec2c7aa7da4640978c63247b615ec0c8ec2c7aa7da4640978c63247b615ec09e25c808a8da4640876f61dd78615ec06ea12b11a8da46409eb12fd978615ec058ad4cf8a5da46401630815b77615ec02829b000a6da4640feedb25f77615ec00874266daada4640
  bbox:
  - -121.523217
  - 45.70819
  - -121.52291
  - 45.708362
  index_anchor_offset_m: 1.26
---

# 90001599 — Loomis, Robert and Mabel, House

1100 State St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `92c300a5-684d-45c1-bc8d-bdc0394d787a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001599.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001599 — Loomis, Robert and Mabel, House (Hood River)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/90001599-Text.pdf` / `90001599-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Mediterranean 2st stucco, low hip roof, south front, casements in flat arches, 2st bay, iron balcony, garage east in footprint; photos S/W.

Model: bespoke `pipeline/manual/90001599.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `92c300a5-684d-45c1-bc8d-bdc0394d787a` (queue area 277 m2, height 4.119353771209717, floors None, score 76.2). Eave 6.3 m, total 8.1 m, 2 modelled storey(s), roof form `hip`, front compass -90deg. Per-edge opening panels and features (bay, balcony, arch, chim) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/90001599.py`; packet `models/oregon/by-gers/92c300a5-684d-45c1-bc8d-bdc0394d787a/` (metadata.json + model.gltf only, 195972 bytes, sha256 d7804e2cf776b7f2...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: two-storey bay and iron balcony absent; projecting bay + balcony porch added.

Regenerated from bespoke `pipeline/manual/90001599.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
