---
nrhp_ref: '93001510'
nrhp_refs_all:
- '93001510'
name: Seelig--Byler House
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 1920 N. Fourteenth St.
gers_id: 6f07c7ae-c44c-40c9-86c6-46be860a5db0
status: held
publishable: false
held_reason: Footprint 221m2 plain 22.2x9.9m rectangle merges house with west 1950s garage/shop/porte-cochere
  described in nomination, needs rematch
lon: -124.2275221
lat: 43.3816341
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001510.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001510.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001510
quality:
  verdict: held
  held_reason: Footprint 221m2 plain 22.2x9.9m rectangle merges house with west 1950s garage/shop/porte-cochere
    described in nomination, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged-garage-shop
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch).'
sculpt: sculpt.py
source_script: pipeline/manual/93001510.py
model_file: models/oregon/coos/models-by-gers/6f07c7ae-c44c-40c9-86c6-46be860a5db0.gltf
index: models/oregon/coos/index.yaml
---

# 93001510 — Seelig--Byler House

1920 N. Fourteenth St., Coos Bay, Coos County, Oregon.

Status **held** — held: Footprint 221m2 plain 22.2x9.9m rectangle merges house with west 1950s garage/shop/porte-cochere described in nomination, needs rematch. GERS `6f07c7ae-c44c-40c9-86c6-46be860a5db0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001510.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-garage-shop

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch).

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001510 — Seelig--Byler House (Coos Bay)**

Verdict: held (pending separate reviewer)
Held reason: Footprint 221m2 plain 22.2x9.9m rectangle merges house with west 1950s garage/shop/porte-cochere described in nomination, needs rematch

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/93001510-Text.pdf` / `93001510-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Craftsman bungalow 2st painted shingle, gable roof gable dormer W+shed dormer E, east full-width glass porch 4 columns, deep overhangs; photos portraits/historic house+shingle detail.

Model: bespoke `pipeline/manual/93001510.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `6f07c7ae-c44c-40c9-86c6-46be860a5db0` (queue area 221 m2, height None, floors None, score 75.3). Eave 6.4 m, total 9.2 m, 2 modelled storey(s), roof form `gable`, front compass 0deg. Per-edge opening panels and features (porch, dorm2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/93001510.py`; packet `models/oregon/by-gers/6f07c7ae-c44c-40c9-86c6-46be860a5db0/` (metadata.json + model.gltf only, 100431 bytes, sha256 6a3ccffc40ccc396...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review (footprint mismatch retained; needs rematch).

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: held: full-width glass porch missing; columned glass porch added, merged-garage hold retained.

Regenerated from bespoke `pipeline/manual/93001510.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
