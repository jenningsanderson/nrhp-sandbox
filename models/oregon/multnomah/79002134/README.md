---
nrhp_ref: '79002134'
nrhp_refs_all:
- '79002134'
name: Kendall, Joseph, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3908 SE Taggart St.
gers_id: c2ce5500-fb09-4b1a-9955-db79221959f6
status: finished
publishable: true
held_reason: null
lon: -122.62224559230769
lat: 45.50240326153846
eave_height_m: 9.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002134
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
source_script: pipeline/manual/79002134.py
model_file: models/oregon/multnomah/models-by-gers/c2ce5500-fb09-4b1a-9955-db79221959f6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62224559230769
  lat: 45.50240326153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000d0a56e1dd2a75ec00c23186250c046408fe4f21fd2a75ec04236dabb50c04640828c2551d4a75ec012b23dc450c046400a2b1554d4a75ec097cadb114ec046404c4b51d3d3a75ec0020b05114ec04640ab6a93d4d3a75ec03efbdbaf4cc04640d690b8c7d2a75ec0a93b05af4cc04640edd286c3d2a75ec067bc08ae4dc04640294af894d2a75ec026fb8cb04dc046407c485398d2a75ec0fc05161b4ec046402f979efad1a75ec02585c31c4ec04640653733fad1a75ec036a2c56350c04640d0a56e1dd2a75ec00c23186250c04640
  bbox:
  - -122.6223345
  - 45.5023402
  - -122.622191
  - 45.5024648
  index_anchor_offset_m: 2.14
---

# 79002134 — Kendall, Joseph, House

3908 SE Taggart St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c2ce5500-fb09-4b1a-9955-db79221959f6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002134.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002134 — Kendall, Joseph, House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/79002134-Text.pdf` / `79002134-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Romanesque/Queen Anne 3st brick 35x45ft stone trim, square turret front corner, round stair bay, arched openings, round-column porch; photos N+W 1889/1909.

Model: bespoke `pipeline/manual/79002134.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `c2ce5500-fb09-4b1a-9955-db79221959f6` (queue area 125 m2, height 10.5, floors 2, score 76.3). Eave 9.0 m, total 12.6 m, 3 modelled storey(s), roof form `hip`, front compass 90deg. Per-edge opening panels and features (towerSq, bayRound, arch, porch) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/79002134.py`; packet `models/oregon/by-gers/c2ce5500-fb09-4b1a-9955-db79221959f6/` (metadata.json + model.gltf only, 138180 bytes, sha256 55e43ca62b9aa6cb...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: square front-corner turret barely read; turret shaft raised to near ridge with conical cap at front corner.

Regenerated from bespoke `pipeline/manual/79002134.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
