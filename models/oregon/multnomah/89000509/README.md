---
nrhp_ref: '89000509'
nrhp_refs_all:
- '89000509'
name: Warren, Frank M., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2545 NW. Westover Rd.
gers_id: 5c8d7601-7382-4817-a87f-b9835c3cc4bf
status: finished
publishable: true
held_reason: null
lon: -122.70448807619047
lat: 45.52890164285714
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000509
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
source_script: pipeline/manual/89000509.py
model_file: models/oregon/multnomah/models-by-gers/5c8d7601-7382-4817-a87f-b9835c3cc4bf.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70448807619047
  lat: 45.52890164285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 010300000001000000150000000dc0ab8a15ad5ec0210725ccb4c34640d71f178b15ad5ec038e7960cb6c34640a1794a1817ad5ec0cda66d0db6c34640a1794a1817ad5ec056bec2ddb4c3464012a5bdc117ad5ec0803d70dfb4c34640b2857bc017ad5ec056629e95b4c34640c97cf61219ad5ec06ea46c91b4c3464094dc611319ad5ec0225b4c22b1c34640472e49af17ad5ec0641cc81fb1c34640f42feeab17ad5ec016dba4a2b1c34640b9bb181417ad5ec0ed5bf7a0b1c34640c5dcff1117ad5ec082919735b1c346404ef1b8a816ad5ec06a4fc939b1c34640b931e2a716ad5ec0b1e72109b1c3464031f8ea9914ad5ec005e67c0cb1c3464084f6459d14ad5ec0345074b8b1c34640ae30d86814ad5ec0221395b2b1c3464084b12a6714ad5ec06f206e98b2c346405b7a34d513ad5ec0b1e1e995b2c34640c6ba5dd413ad5ec0b5c6fbccb4c346400dc0ab8a15ad5ec0210725ccb4c34640
  bbox:
  - -122.7046555
  - 45.5288402
  - -122.7043353
  - 45.5289933
  index_anchor_offset_m: 1.89
---

# 89000509 — Warren, Frank M., House

2545 NW. Westover Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `5c8d7601-7382-4817-a87f-b9835c3cc4bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000509.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000509 — Warren, Frank M., House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/89000509-Text.pdf` / `89000509-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Arts&Crafts 2.5st stucco, clipped-gable roof, shed/gable/eyelid dormers, stone entry bay, bow+rect bays, big south brick chimney; photo main entry.

Model: bespoke `pipeline/manual/89000509.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `5c8d7601-7382-4817-a87f-b9835c3cc4bf` (queue area 320 m2, height 7.4408979415893555, floors 1, score 76.1). Eave 6.8 m, total 10.6 m, 2 modelled storey(s), roof form `hipsteep`, front compass -90deg. Per-edge opening panels and features (bayRound, dorm3, chim2, porch) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/89000509.py`; packet `models/oregon/by-gers/5c8d7601-7382-4817-a87f-b9835c3cc4bf/` (metadata.json + model.gltf only, 145208 bytes, sha256 06081c33c39dccf5...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: clipped-gable/dormer/entry-bay composition flattened; front gablet + projecting entry bay added.

Regenerated from bespoke `pipeline/manual/89000509.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
