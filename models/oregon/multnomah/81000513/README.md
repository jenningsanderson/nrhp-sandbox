---
nrhp_ref: '81000513'
nrhp_refs_all:
- '81000513'
name: Adams, Charles F., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2363 NW Flanders
gers_id: 8e750579-7955-4e77-a8a2-eb026fda522d
status: finished
publishable: true
held_reason: null
lon: -122.699812
lat: 45.525718
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000513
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
source_script: pipeline/manual/81000513.py
model_file: models/oregon/multnomah/models-by-gers/8e750579-7955-4e77-a8a2-eb026fda522d.gltf
index: models/oregon/multnomah/index.yaml
---

# 81000513 — Adams, Charles F., House

2363 NW Flanders, Portland, Multnomah County, Oregon.

Status **finished**. GERS `8e750579-7955-4e77-a8a2-eb026fda522d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000513.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000513 — Adams, Charles F., House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/81000513-Text.pdf` / `81000513-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Georgian Revival brick 2.5st ~54x50ft, wide hip roof classical cornice, south facade Ionic hip portico, brick quoins, bay west, dormers, 2 chimneys; photos W+S/S+E 1924.

Model: bespoke `pipeline/manual/81000513.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `8e750579-7955-4e77-a8a2-eb026fda522d` (queue area 299 m2, height 8.3, floors 2, score 75.1). Eave 7.0 m, total 10.4 m, 2 modelled storey(s), roof form `hip`, front compass -90deg. Per-edge opening panels and features (portico, dorm2, bay, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/81000513.py`; packet `models/oregon/by-gers/8e750579-7955-4e77-a8a2-eb026fda522d/` (metadata.json + model.gltf only, 122300 bytes, sha256 0cc59048bbb9faa4...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: Ionic hip portico token-sized; two-storey columned portico + classical cornice band added.

Regenerated from bespoke `pipeline/manual/81000513.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
