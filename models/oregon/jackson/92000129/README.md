---
nrhp_ref: '92000129'
nrhp_refs_all:
- '92000129'
name: Merritt, John W., House and Store
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 117 E. Pine St.
gers_id: 51a8576e-0489-40ae-bd18-c023be9f56f5
status: finished
publishable: true
held_reason: null
lon: -122.91704349999999
lat: 42.37460051111111
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000129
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
source_script: pipeline/manual/92000129.py
model_file: models/oregon/jackson/models-by-gers/51a8576e-0489-40ae-bd18-c023be9f56f5.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.91704349999999
  lat: 42.37460051111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000c4414294afba5ec05669e624ef2f45407d224f92aeba5ec00ee5fa2df02f4540c3f6eeeab0ba5ec03bb31314f52f4540c30a5cc3b1ba5ec0055262d7f62f45405ee62accb1ba5ec06488adeaf62f454021f6532db3ba5ec06bc1e677f52f454022895e46b1ba5ec0ae7a6583f12f45403a58ffe7b0ba5ec049c961e6f12f4540c4414294afba5ec05669e624ef2f4540
  bbox:
  - -122.9171861
  - 42.3744856
  - -122.916905
  - 42.3747228
  index_anchor_offset_m: 2.63
---

# 92000129 — Merritt, John W., House and Store

117 E. Pine St., Central Point, Jackson County, Oregon.

Status **finished**. GERS `51a8576e-0489-40ae-bd18-c023be9f56f5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000129.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000129 — Merritt, John W., House and Store (Central Point)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/92000129-Text.pdf` / `92000129-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Frame store 15x40ft false-front parapet gable, recessed entry/display windows, 27x51ft residence cross-gable behind, shiplap; photos S+W.

Model: bespoke `pipeline/manual/92000129.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `51a8576e-0489-40ae-bd18-c023be9f56f5` (queue area 211 m2, height 4.688270568847656, floors None, score 76.3). Eave 3.9 m, total 6.2 m, 1 modelled storey(s), roof form `gable`, front compass -90deg. Per-edge opening panels and features (falsefront, store, porch) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/92000129.py`; packet `models/oregon/by-gers/51a8576e-0489-40ae-bd18-c023be9f56f5/` (metadata.json + model.gltf only, 50050 bytes, sha256 392698f7bb1e7de4...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: false-front parapet gable and display storefront missing; parapet panel + tall display glazing added on front.

Regenerated from bespoke `pipeline/manual/92000129.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
