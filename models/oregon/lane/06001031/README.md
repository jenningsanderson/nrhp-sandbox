---
nrhp_ref: '06001031'
nrhp_refs_all:
- '06001031'
name: Rice Apartments
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 360 W. 13th Ave.
gers_id: d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d
status: finished
publishable: true
held_reason: null
lon: -123.0978864
lat: 44.0453096
eave_height_m: 6.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001031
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
source_script: pipeline/manual/06001031.py
model_file: models/oregon/lane/models-by-gers/d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.0978864
  lat: 44.0453096
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cba0dae044c65ec051f9d7f2ca0546400ef8fc3042c65ec0e085add9ca0546408542041c42c65ec060c8ea56cf05464042ebe1cb44c65ec0d13b1570cf054640cba0dae044c65ec051f9d7f2ca054640
  bbox:
  - -123.097954
  - 44.045253
  - -123.097785
  - 44.045393
  index_anchor_offset_m: 2.01
---

# 06001031 — Rice Apartments

360 W. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001031.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06001031 — Rice Apartments (Eugene)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/06001031-Text.pdf` / `06001031-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Colonial Revival Regency apartments 2st red brick, shallow intersecting hips central flat, north symmetrical front, centered door porch hood, paired 6/6 sash, side bays; photos N+W/E.

Model: bespoke `pipeline/manual/06001031.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d` (queue area 200 m2, height 6.211623191833496, floors None, score 75.2). Eave 6.4 m, total 7.8 m, 2 modelled storey(s), roof form `hip`, front compass 90deg. Per-edge opening panels and features (porch, band) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/06001031.py`; packet `models/oregon/by-gers/d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d/` (metadata.json + model.gltf only, 85126 bytes, sha256 6287352b74af260c...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: centered door porch hood and side bays weak; columned entry porch + both side bays added.

Regenerated from bespoke `pipeline/manual/06001031.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
