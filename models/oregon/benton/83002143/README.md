---
nrhp_ref: '83002143'
nrhp_refs_all:
- '83002143'
name: Woodward, Elias, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 442 NW 4th St.
gers_id: 80be9b58-e06e-49ec-be77-49b905df5736
status: finished
publishable: true
held_reason: null
lon: -123.26032618461538
lat: 44.568426023076924
eave_height_m: 5.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002143
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/83002143.py
model_file: models/oregon/benton/models-by-gers/80be9b58-e06e-49ec-be77-49b905df5736.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26032618461538
  lat: 44.568426023076924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000fde2ad4ea9d05ec0bb5e9a22c048464015fa0560a8d05ec0455c4aa7bf484640459847a3a7d05ec08be83290c2484640fd2d01f8a7d05ec0c6d2d1bbc24846406f2efeb6a7d05ec0aed282bcc3484640df56d526a9d05ec013f4177ac4484640c714072ba9d05ec007bc276ac4484640a30ada3faad05ec0ddf4c2f8c4484640d879c0e1aad05ec06d73637ac2484640bb078d05aad05ec0f06b2409c2484640c17fa955aad05ec0c149e4ccc0484640f7c6b546a9d05ec03e0fa441c0484640fde2ad4ea9d05ec0bb5e9a22c0484640
  bbox:
  - -123.2604298
  - 44.5683488
  - -123.2602318
  - 44.5685111
  index_anchor_offset_m: 0.55
---

# 83002143 — Woodward, Elias, House

442 NW 4th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `80be9b58-e06e-49ec-be77-49b905df5736`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002143.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002143 — Woodward, Elias, House (Corvallis)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Rural Gothic 1871, 2st plank L plan main 20x40ft long N-S east principal, kitchen ell west north, steep gable ridge long axis cross gable south wing, wall dormer over front porch shed dormer, gabled 2st bay south, weatherboards, scalloped vergeboards east gable, bracketed bay, delicate front porch columns, brick chimneys/foundation. Photos east porch dormer bay

Model: bespoke `pipeline/manual/83002143.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 176 m2, GERS `80be9b58-e06e-49ec-be77-49b905df5736`).
Eave 5.8 m, total 9.4 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable scaled 0.92.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/83002143.py`; packet `models/oregon/by-gers/80be9b58-e06e-49ec-be77-49b905df5736/model.gltf` +
`metadata.json` (92742 bytes, sha256 622cd33996061c19…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/83002143.py`: delicate front porch, wall dormer and gabled south bay were a slab/box; added columned porch, bay and gablet. Regenerated; render3 viewed (render3). Verdict: Publishable.
