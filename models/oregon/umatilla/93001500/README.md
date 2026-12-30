---
nrhp_ref: '93001500'
nrhp_refs_all:
- '93001500'
name: Ireland, Sarah E., House
state: oregon
county: Umatilla
county_slug: umatilla
city: Milton--Freewater
address: 311 S. Main St.
gers_id: ac4148c7-541e-468a-bed5-96250ea94c72
status: finished
publishable: true
held_reason: null
lon: -118.38719472
lat: 45.93229184
eave_height_m: 3.7
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001500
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
source_script: pipeline/manual/93001500.py
model_file: models/oregon/umatilla/models-by-gers/ac4148c7-541e-468a-bed5-96250ea94c72.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.38719472
  lat: 45.93229184
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000b258d471c6985dc022533e0455f74640115e7127c7985dc050e50f6157f7464045685fd4c9985dc0276c9ad255f746401c03571ec9985dc0f9d9c87553f74640b258d471c6985dc022533e0455f74640
  bbox:
  - -118.3873187
  - 45.9322345
  - -118.3871121
  - 45.9323541
  index_anchor_offset_m: 1.62
---

# 93001500 — Ireland, Sarah E., House

311 S. Main St., Milton--Freewater, Umatilla County, Oregon.

Status **finished**. GERS `ac4148c7-541e-468a-bed5-96250ea94c72`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001500.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001500 — Ireland, Sarah E., House (Milton--Freewater)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/93001500-Text.pdf` / `93001500-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Italianate 1st 948sqft weatherboard, flat-top hip, bracketed eaves, west front porch, octagonal bay, brick chimney, belvedere; photos W/S/E.

Model: bespoke `pipeline/manual/93001500.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `ac4148c7-541e-468a-bed5-96250ea94c72` (queue area 119 m2, height 4.906810760498047, floors None, score 76.3). Eave 3.7 m, total 5.4 m, 1 modelled storey(s), roof form `hip`, front compass 180deg. Per-edge opening panels and features (porch, bay, chim, band) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/93001500.py`; packet `models/oregon/by-gers/ac4148c7-541e-468a-bed5-96250ea94c72/` (metadata.json + model.gltf only, 46481 bytes, sha256 799011be9ce4e21e...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: documented belvedere absent and west porch token-sized; belvedere on flat-top hip + columned porch added.

Regenerated from bespoke `pipeline/manual/93001500.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
