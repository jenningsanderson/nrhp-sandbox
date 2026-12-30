---
nrhp_ref: '82003738'
nrhp_refs_all:
- '82003738'
name: Oregon State Forester's Office Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 2600 State St.
gers_id: 338a4357-e3d1-4cca-8768-27762f53a93f
status: finished
publishable: true
held_reason: null
lon: -123.00776384999999
lat: 44.93101927857143
eave_height_m: 4.3
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003738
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
source_script: pipeline/manual/82003738.py
model_file: models/oregon/marion/models-by-gers/338a4357-e3d1-4cca-8768-27762f53a93f.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.00776384999999
  lat: 44.93101927857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e000000cb06e3f17ec05ec0ddff11972d77464035cb0aea80c05ec06b6c0abf2f7746405ed1521e82c05ec07e9bb45f2d7746405f926f5b80c05ec01f0f7d772b774640b7d100de82c05ec02882380f27774640ee1ba90881c05ec02f03290c257746401fc3bef87dc05ec04447bc862a774640cc9651d17dc05ec032dcca5c2a77464031d527147dc05ec0c03456ac2b774640ccc7ff2e7dc05ec06d640dcd2b774640f60192fa7cc05ec03132b7312c7746401f08da2e7ec05ec0ef0edf782d7746406c4661727ec05ec084447f0d2d774640cb06e3f17ec05ec0ddff11972d774640
  bbox:
  - -123.0079875
  - 44.9308181
  - -123.0076281
  - 44.9311446
  index_anchor_offset_m: 4.25
---

# 82003738 — Oregon State Forester's Office Building

2600 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `338a4357-e3d1-4cca-8768-27762f53a93f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003738.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003738 — Oregon State Forester's Office Building (Salem)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/82003738-Text.pdf` / `82003738-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Arts&Crafts 1.5st L-plan 74x100ft, basalt flagstone front/chimneys, fir weatherboard, cedar-shake gable/hip roofs, hip dormers, NE front; photos NE.

Model: bespoke `pipeline/manual/82003738.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `338a4357-e3d1-4cca-8768-27762f53a93f` (queue area 448 m2, height 7.183642387390137, floors None, score 76.3). Eave 4.3 m, total 8.2 m, 2 modelled storey(s), roof form `cross`, front compass 45deg. Per-edge opening panels and features (dorm2, chim, porch, stoneband) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/82003738.py`; packet `models/oregon/by-gers/338a4357-e3d1-4cca-8768-27762f53a93f/` (metadata.json + model.gltf only, 163481 bytes, sha256 936e5bf78c5569f2...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: basalt stone front and dormered gable read as plain sprawling hip; stone base band, front gablet and stone chimney added.

Regenerated from bespoke `pipeline/manual/82003738.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
