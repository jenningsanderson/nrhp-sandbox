---
nrhp_ref: '97000136'
nrhp_refs_all:
- '97000136'
name: Pierce, Edgar T., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1610 Fir St., S
gers_id: 65166a53-f97d-4248-a03c-de531d5c6528
status: finished
publishable: true
held_reason: null
lon: -123.04702010000001
lat: 44.925027199999995
eave_height_m: 6.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000136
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
source_script: pipeline/manual/97000136.py
model_file: models/oregon/marion/models-by-gers/65166a53-f97d-4248-a03c-de531d5c6528.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04702010000001
  lat: 44.925027199999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e000000766f456202c35ec0dc48d9226976464046bafa0c03c35ec0b3b5be486876464028ccc52904c35ec054ad855968764640aa7ccf4804c35ec002791b4064764640d52fc7e102c35ec079c3222b647646404675dfd602c35ec0f60ce1986576464011340b5902c35ec0ba505491657646402876d95402c35ec06105532866764640ca8745b101c35ec0670a421e66764640b84a66ab01c35ec054e1cff066764640b939950c00c35ec0c4d8f80269764640a0223dfb00c35ec0119e1a796a764640f9c32a3902c35ec0ad6818e368764640766f456202c35ec0dc48d92269764640
  bbox:
  - -123.0471365
  - 44.9249319
  - -123.046878
  - 44.9251243
  index_anchor_offset_m: 1.75
---

# 97000136 — Pierce, Edgar T., House

1610 Fir St., S, Salem, Marion County, Oregon.

Status **finished**. GERS `65166a53-f97d-4248-a03c-de531d5c6528`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000136.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000136 — Pierce, Edgar T., House (Salem)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/97000136-Text.pdf` / `97000136-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: French Renaissance painted brick 2st oblique wings 45deg, high hip roofs dormers, central octagonal entry tower tent roof, polygonal bay, tall corbelled chimneys; photos front/side.

Model: bespoke `pipeline/manual/97000136.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `65166a53-f97d-4248-a03c-de531d5c6528` (queue area 203 m2, height 6.509922981262207, floors None, score 75.0). Eave 6.8 m, total 11.4 m, 2 modelled storey(s), roof form `hipsteep`, front compass 180deg. Per-edge opening panels and features (towerOct, dorm2, bay, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/97000136.py`; packet `models/oregon/by-gers/65166a53-f97d-4248-a03c-de531d5c6528/` (metadata.json + model.gltf only, 118808 bytes, sha256 3d1fb3b6a59ca1b7...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: central octagonal entry tower flattened; octagonal turret with tent spire + arched entry added.

Regenerated from bespoke `pipeline/manual/97000136.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
