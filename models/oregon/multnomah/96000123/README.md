---
nrhp_ref: '96000123'
nrhp_refs_all:
- '96000123'
name: Neighbors of Woodcraft Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1410 SW. Morrison St.
gers_id: 502dc10d-1b96-439a-bfd9-b7e365230609
status: finished
publishable: true
held_reason: null
lon: -122.6866426
lat: 45.5209888
eave_height_m: 30.7
total_height_m: 31.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000123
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
source_script: pipeline/manual/96000123.py
model_file: models/oregon/multnomah/models-by-gers/502dc10d-1b96-439a-bfd9-b7e365230609.gltf
index: models/oregon/multnomah/index.yaml
---

# 96000123 — Neighbors of Woodcraft Building

1410 SW. Morrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `502dc10d-1b96-439a-bfd9-b7e365230609`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000123.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000123 — Neighbors of Woodcraft Building (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Moderne 1928, 8-story (10 levels) brick veneer tan-orange terra cotta trim, 100x140ft parcel, rusticated base, corner pilasters, gargoyles above large arched street windows, arched Morrison entrance voussoirs, belt courses 4th/6th/7th, brick cornice, flat built-up roof, east large Lodge windows. Photos north/east brick arches, south plain

Model: bespoke `pipeline/manual/96000123.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 1253 m2, GERS `502dc10d-1b96-439a-bfd9-b7e365230609`).
Eave 30.7 m, total 31.4 m, roof `flat_roof`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: arched panels replaced with tall panels and bay spacing widened (glTF size) while keeping belt courses/cornice.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/96000123.py`; packet `models/oregon/by-gers/502dc10d-1b96-439a-bfd9-b7e365230609/model.gltf` +
`metadata.json` (581054 bytes, sha256 7db019b5faf1abe4…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/96000123.py`: arched Morrison entrance and rusticated base were absent from the plain brick block; added arched entrance front and stone base. Regenerated; render3 viewed (render3). Verdict: Publishable.
