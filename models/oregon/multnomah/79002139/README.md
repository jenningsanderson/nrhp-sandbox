---
nrhp_ref: '79002139'
nrhp_refs_all:
- '79002139'
name: Piggott, Charles, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2591 SW Buckingham Ter.
gers_id: b7d5943e-9aa2-4ad0-9fe8-f6a6e55e84fc
status: finished
publishable: true
held_reason: null
lon: -122.68711748000001
lat: 45.50636052
eave_height_m: 9.3
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002139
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
source_script: pipeline/manual/79002139.py
model_file: models/oregon/multnomah/models-by-gers/b7d5943e-9aa2-4ad0-9fe8-f6a6e55e84fc.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68711748000001
  lat: 45.50636052
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000eba7ffacf9ab5ec0e8e73c19d2c046407f619e3afbab5ec0bf12a342d0c04640b6357dd1f9ab5ec0baff7ee7cdc04640227cde43f8ab5ec07894efbecfc04640eba7ffacf9ab5ec0e8e73c19d2c04640
  bbox:
  - -122.6872088
  - 45.5062837
  - -122.6870279
  - 45.5064117
  index_anchor_offset_m: 1.41
---

# 79002139 — Piggott, Charles, House

2591 SW Buckingham Ter., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b7d5943e-9aa2-4ad0-9fe8-f6a6e55e84fc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002139.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002139 — Piggott, Charles, House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/79002139-Text.pdf` / `79002139-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Piggott Castle Romanesque castellated brick 2-3st, north front, 3st round corner bay, arcuated 3rd story, polygonal west bay, crenellated parapet; photos N/W+E.

Model: bespoke `pipeline/manual/79002139.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `b7d5943e-9aa2-4ad0-9fe8-f6a6e55e84fc` (queue area 101 m2, height 9.3, floors 3, score 76.1). Eave 9.3 m, total 10.1 m, 3 modelled storey(s), roof form `flat`, front compass 90deg. Per-edge opening panels and features (bayRound, arch, band, crenel) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/79002139.py`; packet `models/oregon/by-gers/b7d5943e-9aa2-4ad0-9fe8-f6a6e55e84fc/` (metadata.json + model.gltf only, 154310 bytes, sha256 036d9c26eb6b34b8...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: crenellated parapet and round corner bay missing; parapet band, projecting bay and arched front added.

Regenerated from bespoke `pipeline/manual/79002139.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
