---
nrhp_ref: '87001523'
nrhp_refs_all:
- '87001523'
name: Baldwin, Thomas M., House
state: oregon
county: Crook
county_slug: crook
city: Prineville
address: 126 W. First St.
gers_id: ad241baa-685b-43b6-ab2a-e7a9d8be1d3b
status: held
publishable: false
held_reason: 'footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2)'
lon: -120.8479926
lat: 44.3007456
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001523.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001523.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001523
quality:
  verdict: held
  held_reason: 'footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2)'
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2)'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination
    house 41.6x38.6ft (~150m2) independentReview: azimuth to north veranda front; second dormer (dormers
    each elevation), total to chimney 11.0; held confirmed (366m2 vs 41.6x38.6ft)'
sculpt: sculpt.py
source_script: pipeline/manual/87001523.py
model_file: models/oregon/crook/models-by-gers/ad241baa-685b-43b6-ab2a-e7a9d8be1d3b.gltf
index: models/oregon/crook/index.yaml
---

# 87001523 — Baldwin, Thomas M., House

126 W. First St., Prineville, Crook County, Oregon.

Status **held** — held: footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2). GERS `ad241baa-685b-43b6-ab2a-e7a9d8be1d3b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001523.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2)

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2)

## Judge / review summary

Review verdicts: Verdict: Held — footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2) independentReview: azimuth to north veranda front; second dormer (dormers each elevation), total to chimney 11.0; held confirmed (366m2 vs 41.6x38.6ft)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001523 — Baldwin, Thomas M., House (Prineville)**

Verdict: Held — footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5-story wood-frame Colonial Revival/Craftsman, narrow weatherboard, hipped roof dormers each elevation, wrap veranda Tuscan columns, massive brick chimney; photo north front; nomination 41.6x38.6ft vs footprint 366m2

Model: bespoke `pipeline/manual/87001523.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 366 m2, GERS `ad241baa-685b-43b6-ab2a-e7a9d8be1d3b`).
Eave 7.0 m, total/ridge 10.5 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
dormer(b,b.cx,b.cy+4.5,7.6,w=1.6,d=1.4,h=1.2,yaw=3.14159); chimney_at(b,b.cx+3,b.cy,11.0). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/87001523.py`; packet `models/oregon/by-gers/ad241baa-685b-43b6-ab2a-e7a9d8be1d3b/model.gltf` +
`metadata.json` (183521 bytes, sha256 b700f24b620a…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: azimuth to north veranda front; second dormer (dormers each elevation), total to chimney 11.0; held confirmed (366m2 vs 41.6x38.6ft).

Render3: render3. Verdict: held. Held reason: footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2).
