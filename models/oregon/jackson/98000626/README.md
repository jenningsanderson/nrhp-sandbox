---
nrhp_ref: '98000626'
nrhp_refs_all:
- '98000626'
name: Whited, Harry L., House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 321 N. Main
gers_id: ebb37530-4bac-4d58-a32b-2ad9db0234a5
status: finished
publishable: true
held_reason: null
lon: -122.71972258000001
lat: 42.202484
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000626.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000626.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000626
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge
    second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/98000626.py
model_file: models/oregon/jackson/models-by-gers/ebb37530-4bac-4d58-a32b-2ad9db0234a5.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71972258000001
  lat: 42.202484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000050000007ae46abf10ae5ec0b8414871e9194540bd699f330eae5ec076c24b70ea1945403a88e7b60eae5ec0aa115553ed194540c2621e4311ae5ec0ec905154ec1945407ae46abf10ae5ec0b8414871e9194540
  bbox:
  - -122.7198036
  - 42.2024366
  - -122.7196168
  - 42.2025551
  index_anchor_offset_m: 1.66
---

# 98000626 — Whited, Harry L., House

321 N. Main, Ashland, Jackson County, Oregon.

Status **finished**. GERS `ebb37530-4bac-4d58-a32b-2ad9db0234a5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000626.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Rear ell/shed merged in rectangle, assumptive

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000626 — Whited, Harry L., House (Ashland)**

Verdict: held (pending separate reviewer)
Held reason: Footprint 134m2 full rectangle 13.2x10.1m vs 30x32ft (89m2) house+veranda/bay; oversize rectangle merges rear ell/shed/yard, needs rematch

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/98000626-Text.pdf` / `98000626-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Queen Anne cottage 1.5st L 30x32ft, front-gable+jerkin wing, shiplap, north front, veranda octagonal tent belvedere, cutaway bay, eyebrow dormer.

Model: bespoke `pipeline/manual/98000626.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `ebb37530-4bac-4d58-a32b-2ad9db0234a5` (queue area 134 m2, height 7.36592960357666, floors None, score 76.1). Eave 4.1 m, total 7.9 m, 2 modelled storey(s), roof form `cross`, front compass 90deg. Per-edge opening panels and features (porch, gazebo, bay, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/98000626.py`; packet `models/oregon/by-gers/ebb37530-4bac-4d58-a32b-2ad9db0234a5/` (metadata.json + model.gltf only, 89404 bytes, sha256 6fef87a3cdbbea73...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review (footprint mismatch retained; needs rematch).

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: held: veranda belvedere absent; columned veranda + belvedere added, footprint hold retained.

Regenerated from bespoke `pipeline/manual/98000626.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
