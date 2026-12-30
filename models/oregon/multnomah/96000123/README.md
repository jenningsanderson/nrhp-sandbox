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
lon: -122.686697475
lat: 45.5208595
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
anchor:
  lon: -122.686697475
  lat: 45.5208595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000c0000006ff607caedab5ec0c3c2a453b2c24640483657cdf3ab5ec0a9a27895b5c24640be8e931df6ab5ec0b9122631adc2464005977d0df7ab5ec0d30440cba9c24640419e5dbef5ab5ec03e5f0e16a9c24640b8a34973f5ab5ec03297af26aac246403744cb70f2ab5ec03fa7c585a8c24640a8cefe9bf2ab5ec01b75bee9a7c24640c68b8521f2ab5ec02d5679a7a7c24640ddfb6541f2ab5ec05d50df32a7c2464061f7c209f1ab5ec081e4428aa6c246406ff607caedab5ec0c3c2a453b2c24640
  bbox:
  - -122.6869539
  - 45.5207074
  - -122.6863885
  - 45.5211665
  index_anchor_offset_m: 14.92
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
