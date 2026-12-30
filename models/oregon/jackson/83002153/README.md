---
nrhp_ref: '83002153'
nrhp_refs_all:
- '83002153'
name: Hafer, Edgar F., House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 426 W. 6th St.
gers_id: d2d09496-a72d-4c68-bd70-b83102a4967e
status: held
publishable: false
held_reason: Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges funeral-home
  additions/adjacent mass, needs rematch/split
lon: -122.8784555
lat: 42.325134
eave_height_m: 7.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002153
quality:
  verdict: held
  held_reason: Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges
    funeral-home additions/adjacent mass, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 1287m2/62x70m complex vs nomination ~80x68ft
    (24.4x20.7m,505m2) house; merges funeral-home additions/adjacent mass, needs rematch/split | Verdict:
    held'
sculpt: sculpt.py
source_script: pipeline/manual/83002153.py
model_file: models/oregon/jackson/models-by-gers/d2d09496-a72d-4c68-bd70-b83102a4967e.gltf
index: models/oregon/jackson/index.yaml
---

# 83002153 — Hafer, Edgar F., House

426 W. 6th St., Medford, Jackson County, Oregon.

Status **held** — held: Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges funeral-home additions/adjacent mass, needs rematch/split. GERS `d2d09496-a72d-4c68-bd70-b83102a4967e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002153.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged

## Gaps

- Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges funeral-home additions/adjacent mass, needs rematch/split; modelled on footprint as held packet, excluded from publishable
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges funeral-home additions/adjacent mass, needs rematch/split | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002153 — Hafer, Edgar F., House (Medford)**

Verdict: Held — Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges funeral-home additions/adjacent mass, needs rematch/split

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/83002153-Text.pdf`, `83002153-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1905 Colonial Revival 2.5st clapboard ~80x68ft, hip roof hipped dormer each slope, cross gable west, 2 massive stone chimneys; photo hip/dormers/portico

Model: bespoke `pipeline/manual/83002153.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 1287 m2, GERS `d2d09496-a72d-4c68-bd70-b83102a4967e`).
Eave 7.4 m, total 10.8 m, roof `hip`, floors/opening rows 3.
Features written in script: columns, pediment, dormers, chim.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Held packet excluded from publishable; needs rematch/split before publishing. Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/83002153.py`; packet `models/oregon/by-gers/d2d09496-a72d-4c68-bd70-b83102a4967e/model.gltf` +
`metadata.json` (508863 bytes, sha256 190249c1ad1d…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/83002153-Text.pdf`), nomination photos viewed (`83002153-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed: 1287m2 complex vs 80x68ft house; azimuth corrected toward principal facade/portico. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
