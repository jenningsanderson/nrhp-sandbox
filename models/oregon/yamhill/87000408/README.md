---
nrhp_ref: '87000408'
nrhp_refs_all:
- '87000408'
name: Stuart, Dr., House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 103 Ferry St.
gers_id: 9c27efbc-2ff9-427e-8c2d-5f0d40835cb3
status: held
publishable: false
held_reason: Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings;
  footprint-fit 1.5/5, held pending split/redraw.
lon: -123.0731612
lat: 45.2216848
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000408
quality:
  verdict: held
  held_reason: Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings;
    footprint-fit 1.5/5, held pending split/redraw.
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/87000408.py
model_file: models/oregon/yamhill/models-by-gers/9c27efbc-2ff9-427e-8c2d-5f0d40835cb3.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000408 — Stuart, Dr., House

103 Ferry St., Dayton, Yamhill County, Oregon.

Status **held** — held: Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings; footprint-fit 1.5/5, held pending split/redraw.. GERS `9c27efbc-2ff9-427e-8c2d-5f0d40835cb3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000408.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 179m2 bbox19x18m vs nomination 25x34ft (79m2) L-plan house; merges additions/outbuildings, needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000408 — Stuart, Dr., House (Dayton)**

Verdict: Held for rematch
Held reason: Footprint 179m2 bbox19x18m vs nomination 25x34ft (79m2) L-plan house; merges additions/outbuildings, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: L-plan 2st shiplap, gable roof boxed eaves, 1/1 sash, shed-roof front porch chamfered posts, 25x34ft; photo gable front

Model: bespoke `pipeline/manual/87000408.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 179 m2, GERS `9c27efbc-2ff9-427e-8c2d-5f0d40835cb3`).
Eave 6.0 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch was on long side; moved to gable front, held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/87000408.py`; packet `models/oregon/by-gers/9c27efbc-2ff9-427e-8c2d-5f0d40835cb3/model.gltf` +
`metadata.json` (94073 bytes, sha256 31a7c6ce4622…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000408-Text.pdf`), nomination photos viewed (`87000408-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; porch narrowed to gable-front shed porch, azimuth to NW front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 179m2 bbox19x18m vs nomination 25x34ft (79m2) L-plan house; merges additions/outbuildings, needs rematch
