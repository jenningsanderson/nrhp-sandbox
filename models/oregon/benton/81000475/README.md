---
nrhp_ref: '81000475'
nrhp_refs_all:
- '81000475'
name: Kline, Lewis G., House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 308 NW 8th St.
gers_id: 5b160e5c-13bc-48ab-a988-5f402ddaf23d
status: held
publishable: false
held_reason: Footprint 228m2/21.6x17.1m vs ~145m2 floorplate from 3118sqft/2st +porch; oversize merges
  rear mass, needs rematch
lon: -123.2654407
lat: 44.5680195
eave_height_m: 6.7
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000475.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000475.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000475
quality:
  verdict: held
  held_reason: Footprint 228m2/21.6x17.1m vs ~145m2 floorplate from 3118sqft/2st +porch; oversize merges
    rear mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch).'
sculpt: sculpt.py
source_script: pipeline/manual/81000475.py
model_file: models/oregon/benton/models-by-gers/5b160e5c-13bc-48ab-a988-5f402ddaf23d.gltf
index: models/oregon/benton/index.yaml
---

# 81000475 — Kline, Lewis G., House

308 NW 8th St., Corvallis, Benton County, Oregon.

Status **held** — held: Footprint 228m2/21.6x17.1m vs ~145m2 floorplate from 3118sqft/2st +porch; oversize merges rear mass, needs rematch. GERS `5b160e5c-13bc-48ab-a988-5f402ddaf23d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000475.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch).

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000475 — Kline, Lewis G., House (Corvallis)**

Verdict: held (pending separate reviewer)
Held reason: Footprint 228m2/21.6x17.1m vs ~145m2 floorplate from 3118sqft/2st +porch; oversize merges rear mass, needs rematch

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/81000475-Text.pdf` / `81000475-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Italianate 2st shiplap 3118sqft, hip roof boxed cornice, east front, enclosed porch+balcony, tripartite bays, end chimneys; photos E+S/N.

Model: bespoke `pipeline/manual/81000475.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `5b160e5c-13bc-48ab-a988-5f402ddaf23d` (queue area 228 m2, height 5.485808372497559, floors None, score 76.0). Eave 6.7 m, total 8.4 m, 2 modelled storey(s), roof form `hip`, front compass 0deg. Per-edge opening panels and features (porch, balcony, bay, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/81000475.py`; packet `models/oregon/by-gers/5b160e5c-13bc-48ab-a988-5f402ddaf23d/` (metadata.json + model.gltf only, 99142 bytes, sha256 35aae24a93c9471b...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review (footprint mismatch retained; needs rematch).

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: held: enclosed porch/balcony token-sized; full columned porch + balcony band added, hold retained.

Regenerated from bespoke `pipeline/manual/81000475.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
