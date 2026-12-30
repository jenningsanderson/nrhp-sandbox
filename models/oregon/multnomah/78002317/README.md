---
nrhp_ref: '78002317'
nrhp_refs_all:
- '78002317'
name: Holt-Saylor-Liberto House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3625 SW Condor
gers_id: 7671b557-ce15-4b99-8523-2da0da3d9948
status: finished
publishable: true
held_reason: null
lon: -122.67930424444444
lat: 45.49683015555556
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002317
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
source_script: pipeline/manual/78002317.py
model_file: models/oregon/multnomah/models-by-gers/7671b557-ce15-4b99-8523-2da0da3d9948.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67930424444444
  lat: 45.49683015555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000001bd0775c79ab5ec03bdf4f8d97bf464004d9fc0978ab5ec0fa1dd48f97bf46408d77ec0c78ab5ec040aabc789abf4640c139234a7bab5ec099ad06729abf464002fb9e477bab5ec0fa79f8d797bf46408c6e18607aab5ec023f9a5d997bf4640f7ae415f7aab5ec0ad6c1ff296bf46408610a15b79ab5ec0d6ebccf396bf46401bd0775c79ab5ec03bdf4f8d97bf4640
  bbox:
  - -122.6794
  - 45.496794
  - -122.6792016
  - 45.4969016
  index_anchor_offset_m: 3.44
---

# 78002317 — Holt-Saylor-Liberto House

3625 SW Condor, Portland, Multnomah County, Oregon.

Status **finished**. GERS `7671b557-ce15-4b99-8523-2da0da3d9948`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002317.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002317 — Holt-Saylor-Liberto House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/78002317-Text.pdf` / `78002317-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Queen Anne frame 2st+attic, Italian tin-tile roof, east street facade, full-width porch Doric columns, balcony over porch, paired tall windows, gable attic windows; photos W/E+N.

Model: bespoke `pipeline/manual/78002317.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `7671b557-ce15-4b99-8523-2da0da3d9948` (queue area 158 m2, height 5.666220664978027, floors None, score 75.5). Eave 6.8 m, total 9.8 m, 2 modelled storey(s), roof form `gableF`, front compass 0deg. Per-edge opening panels and features (porch, balcony, bay) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/78002317.py`; packet `models/oregon/by-gers/7671b557-ce15-4b99-8523-2da0da3d9948/` (metadata.json + model.gltf only, 85687 bytes, sha256 24a1c94d29f95ef4...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: full-width porch and balcony over it missing; two-tier columned porch/balcony added.

Regenerated from bespoke `pipeline/manual/78002317.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
