---
nrhp_ref: '92001327'
nrhp_refs_all:
- '92001327'
name: Ries--Thompson House
state: oregon
county: Hood River
county_slug: hood_river
city: Parkdale
address: 4993 Baseline Rd.
gers_id: c174b28d-ceab-469c-98e1-b0302d751671
status: finished
publishable: true
held_reason: null
lon: -121.59601785714287
lat: 45.518813557142856
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001327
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
source_script: pipeline/manual/92001327.py
model_file: models/oregon/hood_river/models-by-gers/c174b28d-ceab-469c-98e1-b0302d751671.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.59601785714287
  lat: 45.518813557142856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000b8ec6bb823665ec0f54e609566c2464070de495524665ec07649e6a26bc2464004ac55bb26665ec0b75219106bc2464087d2286e26665ec0308feb9568c24640462b52bc25665ec041fadcbf68c246400b13a16c25665ec0de825b2d66c24640b8ec6bb823665ec0f54e609566c24640
  bbox:
  - -121.596114
  - 45.5187432
  - -121.5959302
  - 45.5189098
  index_anchor_offset_m: 4.9
---

# 92001327 — Ries--Thompson House

4993 Baseline Rd., Parkdale, Hood River County, Oregon.

Status **finished**. GERS `c174b28d-ceab-469c-98e1-b0302d751671`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001327.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001327 — Ries--Thompson House (Parkdale)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/92001327-Text.pdf` / `92001327-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Queen Anne cottage 1st 40x36ft+woodshed in footprint, intersecting metal gables, shiplap, pedimented shingle gable ends, wrap hip porch N+E, cutaway bay north, 2 chimneys; photos historic/W/N.

Model: bespoke `pipeline/manual/92001327.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `c174b28d-ceab-469c-98e1-b0302d751671` (queue area 172 m2, height 2.241931200027466, floors None, score 75.1). Eave 3.6 m, total 6.6 m, 1 modelled storey(s), roof form `cross`, front compass 90deg. Per-edge opening panels and features (porch, bay, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/92001327.py`; packet `models/oregon/by-gers/c174b28d-ceab-469c-98e1-b0302d751671/` (metadata.json + model.gltf only, 55983 bytes, sha256 923502dd6358c0cf...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: wrap hip porch token-sized; full columned wrap porch added.

Regenerated from bespoke `pipeline/manual/92001327.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
