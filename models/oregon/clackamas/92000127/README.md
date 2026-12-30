---
nrhp_ref: '92000127'
nrhp_refs_all:
- '92000127'
name: Latourette, DeWitt Clinton, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 914 Madison St.
gers_id: bc3f5e74-00b7-4d83-8700-6d49682e37f3
status: finished
publishable: true
held_reason: null
lon: -122.60016766999999
lat: 45.35695716
eave_height_m: 6.1
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000127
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
source_script: pipeline/manual/92000127.py
model_file: models/oregon/clackamas/models-by-gers/bc3f5e74-00b7-4d83-8700-6d49682e37f3.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60016766999999
  lat: 45.35695716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000947fd2f569a65ec087d80528b2ad46401d7ae6406aa65ec069ed6c7eb2ad464028f4554d6ba65ec0b862da92b0ad464071395e8168a65ec0669e019aadad46409b45de2868a65ec0773705e8adad464048d7f10467a65ec0f3661e0ab0ad4640a161d63068a65ec09f06674bb1ad4640f48d435868a65ec04cace7ffb0ad46403b376dc669a65ec0936c1a80b2ad4640947fd2f569a65ec087d80528b2ad4640
  bbox:
  - -122.6002992
  - 45.3568604
  - -122.6000378
  - 45.3570099
  index_anchor_offset_m: 1.57
---

# 92000127 — Latourette, DeWitt Clinton, House

914 Madison St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `bc3f5e74-00b7-4d83-8700-6d49682e37f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000127.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000127 — Latourette, DeWitt Clinton, House (Oregon City)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/92000127-Text.pdf` / `92000127-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Queen Anne vernacular 2st ell, steep gable+hip volume, shiplap/shingle, west facade, wrap hip porch, gabled dormers N+E, polygonal bay; photos facade+S/W.

Model: bespoke `pipeline/manual/92000127.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `bc3f5e74-00b7-4d83-8700-6d49682e37f3` (queue area 173 m2, height 6.7, floors 1, score 76.1). Eave 6.1 m, total 9.6 m, 2 modelled storey(s), roof form `cross`, front compass 180deg. Per-edge opening panels and features (porch, dorm2, chim, bay) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/92000127.py`; packet `models/oregon/by-gers/bc3f5e74-00b7-4d83-8700-6d49682e37f3/` (metadata.json + model.gltf only, 93188 bytes, sha256 4e0b6d4bdf66597c...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: wrap hip porch token-sized vs photo; full columned porch added.

Regenerated from bespoke `pipeline/manual/92000127.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
