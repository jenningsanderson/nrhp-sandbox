---
nrhp_ref: '97000138'
nrhp_refs_all:
- '97000138'
name: Faber, Edward Charles, House
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 445 Manzanita St.
gers_id: 1c19a545-eb96-4bc5-b52f-ae5c33737e2b
status: finished
publishable: true
held_reason: null
lon: -122.9148518
lat: 42.37702116
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000138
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
source_script: pipeline/manual/97000138.py
model_file: models/oregon/jackson/models-by-gers/1c19a545-eb96-4bc5-b52f-ae5c33737e2b.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.9148518
  lat: 42.37702116
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f35487dc8cba5ec09c08d1104430454010ad156d8eba5ec01f91007f423045408e5e68098dba5ec0159392793f3045403c6645798bba5ec0910a630b41304540f35487dc8cba5ec09c08d11044304540
  bbox:
  - -122.914943
  - 42.3769371
  - -122.9147628
  - 42.3770772
  index_anchor_offset_m: 1.56
---

# 97000138 — Faber, Edward Charles, House

445 Manzanita St., Central Point, Jackson County, Oregon.

Status **finished**. GERS `1c19a545-eb96-4bc5-b52f-ae5c33737e2b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000138.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000138 — Faber, Edward Charles, House (Central Point)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/97000138-Text.pdf` / `97000138-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Queen Anne Homestead 2st 26x40ft clapboard white, front gable jettied shingle peak, east cross-gable 2st bay, full hip porch Tuscan columns, central chimney; photo c1915.

Model: bespoke `pipeline/manual/97000138.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `1c19a545-eb96-4bc5-b52f-ae5c33737e2b` (queue area 118 m2, height 6.365697383880615, floors None, score 75.5). Eave 6.4 m, total 9.4 m, 2 modelled storey(s), roof form `gableF`, front compass -90deg. Per-edge opening panels and features (porch, bay, chim) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/97000138.py`; packet `models/oregon/by-gers/1c19a545-eb96-4bc5-b52f-ae5c33737e2b/` (metadata.json + model.gltf only, 72987 bytes, sha256 4713275aa56a462c...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: full hip porch token-sized and jettied front gable weak; full columned porch + gablet added.

Regenerated from bespoke `pipeline/manual/97000138.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
