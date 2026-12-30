---
nrhp_ref: '96000625'
nrhp_refs_all:
- '96000625'
name: Mackenzie, Dr. K. A. J. and Cora, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 615 NW 20th Ave.
gers_id: c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124
status: finished
publishable: true
held_reason: null
lon: -122.6928259
lat: 45.5273153
eave_height_m: 9.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000625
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
source_script: pipeline/manual/96000625.py
model_file: models/oregon/multnomah/models-by-gers/c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124.gltf
index: models/oregon/multnomah/index.yaml
---

# 96000625 — Mackenzie, Dr. K. A. J. and Cora, House

615 NW 20th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000625.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000625 — Mackenzie, Dr. K. A. J. and Cora, House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/96000625-Text.pdf` / `96000625-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Richardsonian Romanesque 3st stone/shingle 50x65ft, main gable N-S ridge, hip ell, slate dormers, round tower by west entrance, Roman arches/loggia, stone chimneys; photos front/tower.

Model: bespoke `pipeline/manual/96000625.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124` (queue area 287 m2, height 7.812077522277832, floors 2, score 75.2). Eave 9.6 m, total 14.6 m, 3 modelled storey(s), roof form `gable`, front compass 180deg. Per-edge opening panels and features (towerRound, dorm2, arch, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/96000625.py`; packet `models/oregon/by-gers/c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124/` (metadata.json + model.gltf only, 182491 bytes, sha256 e1ca01021e9e940c...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: round tower by entrance and Roman-arch loggia weak; turret + arched loggia front added.

Regenerated from bespoke `pipeline/manual/96000625.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
