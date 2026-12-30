---
nrhp_ref: '81000474'
nrhp_refs_all:
- '81000474'
name: Hadley-Locke House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 704 NW 9th St.
gers_id: 131787fb-a313-45d4-812c-ac1a41d9886d
status: finished
publishable: true
held_reason: null
lon: -123.26476894615385
lat: 44.57178755384616
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000474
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
source_script: pipeline/manual/81000474.py
model_file: models/oregon/benton/models-by-gers/131787fb-a313-45d4-812c-ac1a41d9886d.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26476894615385
  lat: 44.57178755384616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000628731e9efd05ec00b30873831494640fa0ed99bf3d05ec0457012393349464071fa1f05f4d05ec070f5f7ad314946407819b446f3d05ec0ede8c946314946408396bf8cf3d05ec0f3ab39403049464048afbc9af2d05ec041ed5cbd2f494640601f9dbaf2d05ec0892991442f494640318793eaf1d05ec0a1e128d42e494640c6014fb5f1d05ec06b3ef89a2f49464061f7c209f1d05ec0e22cdb3d2f4946406d01a1f5f0d05ec0ca46318a2f4946406744696ff0d05ec0352b36412f494640628731e9efd05ec00b30873831494640
  bbox:
  - -123.2648938
  - 44.5717416
  - -123.264643
  - 44.5718757
  index_anchor_offset_m: 1.8
---

# 81000474 — Hadley-Locke House

704 NW 9th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `131787fb-a313-45d4-812c-ac1a41d9886d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000474.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000474 — Hadley-Locke House (Corvallis)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/81000474-Text.pdf` / `81000474-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Queen Anne 2.5st frame 65x33ft, shiplap 1st/shingle 2nd, multi-gable roof, east front, south polygonal bay, wrap veranda, 2 brick chimneys, lunette; photos S+E.

Model: bespoke `pipeline/manual/81000474.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `131787fb-a313-45d4-812c-ac1a41d9886d` (queue area 162 m2, height None, floors None, score 76.3). Eave 6.4 m, total 10.4 m, 2 modelled storey(s), roof form `cross`, front compass 0deg. Per-edge opening panels and features (porch, bay, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/81000474.py`; packet `models/oregon/by-gers/131787fb-a313-45d4-812c-ac1a41d9886d/` (metadata.json + model.gltf only, 98610 bytes, sha256 05f9b1129f56897b...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: wrap veranda rendered as a token slab and stringcourse division missing; full-width columned veranda + stringcourse band added.

Regenerated from bespoke `pipeline/manual/81000474.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
