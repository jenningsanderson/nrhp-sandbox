---
nrhp_ref: '85003453'
nrhp_refs_all:
- '85003453'
name: Tower, Maj. Morton, House
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 486 Schetter Ave.
gers_id: 92fa0167-465a-4a55-8e8e-b38bebbb8286
status: finished
publishable: true
held_reason: null
lon: -124.27526786666665
lat: 43.39428755555556
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003453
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
source_script: pipeline/manual/85003453.py
model_file: models/oregon/coos/models-by-gers/92fa0167-465a-4a55-8e8e-b38bebbb8286.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.27526786666665
  lat: 43.39428755555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000033f6ca619c115fc09ff9e64878b24540d9791b9b9d115fc0e6d3be1479b24540324f53709d115fc0d44e289f79b24540c61ffb0f9f115fc09e071cae7ab2454037a79201a0115fc0044fc69d77b2454079e173cc9e115fc07cb372d476b2454085306dee9e115fc052aa8e6676b2454009a2934a9d115fc0cab2165575b2454033f6ca619c115fc09ff9e64878b24540
  bbox:
  - -124.275391
  - 43.3942057
  - -124.2751698
  - 43.3943689
  index_anchor_offset_m: 1.04
---

# 85003453 — Tower, Maj. Morton, House

486 Schetter Ave., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `92fa0167-465a-4a55-8e8e-b38bebbb8286`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003453.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003453 — Tower, Maj. Morton, House (Coos Bay)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/85003453-Text.pdf` / `85003453-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Stick/Eastlake 2st main block+1869 1st ell, steep gables shiplap, south front, 2st rectangular bay, offset hip porch scroll brackets, fishscale upper facade; photos S/SE.

Model: bespoke `pipeline/manual/85003453.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `92fa0167-465a-4a55-8e8e-b38bebbb8286` (queue area 176 m2, height None, floors None, score 75.1). Eave 6.6 m, total 9.8 m, 2 modelled storey(s), roof form `gableF`, front compass -90deg. Per-edge opening panels and features (porch, bay, chim) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/85003453.py`; packet `models/oregon/by-gers/92fa0167-465a-4a55-8e8e-b38bebbb8286/` (metadata.json + model.gltf only, 84504 bytes, sha256 9c3cf61f022bcda8...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: offset hip porch and two-storey bay weak; offset columned porch + projecting bay added.

Regenerated from bespoke `pipeline/manual/85003453.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
