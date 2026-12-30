---
nrhp_ref: '83002178'
nrhp_refs_all:
- '83002178'
name: Wickersham Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 410 NW 18th Ave.
gers_id: 652da229-990b-4a07-b9c5-1d44c2e2340d
status: finished
publishable: true
held_reason: null
lon: -122.68908001818181
lat: 45.52591355454546
eave_height_m: 16.8
total_height_m: 18.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002178
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/83002178.py
model_file: models/oregon/multnomah/models-by-gers/652da229-990b-4a07-b9c5-1d44c2e2340d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68908001818181
  lat: 45.52591355454546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000b0000000b3e721019ac5ec08718af7955c34640f16261881cac5ec034ec415255c34640b05cca541cac5ec0a3daf1704cc34640296e26f018ac5ec0f7065f984cc34640be44060319ac5ec060692ad54fc34640b27f434d19ac5ec00d6bcfd14fc346405260014c19ac5ec0318969954fc34640dbfb54151aac5ec0cb4d2f8c4fc3464052746e241aac5ec07dbe1c2c52c34640766792fd18ac5ec0cab7883952c346400b3e721019ac5ec08718af7955c34640
  bbox:
  - -122.6892415
  - 45.5257703
  - -122.6890221
  - 45.526046
  index_anchor_offset_m: 6.63
---

# 83002178 — Wickersham Apartments

410 NW 18th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `652da229-990b-4a07-b9c5-1d44c2e2340d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002178.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002178 — Wickersham Apartments (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 5st red face brick Jacobethan U-plan 50x96ft west front 3 bays each side center, 4st galvanized oriel bays over segmental tripartite ground, patterned brick/tile spandrels lozenge, parapet gables, terra-cotta arched entry balconet; photos north/west + west detail

Model: bespoke `pipeline/manual/83002178.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 447 m2, GERS `652da229-990b-4a07-b9c5-1d44c2e2340d`).
Eave 16.8 m, total 18.2 m, roof `flat`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.


Files: script `pipeline/manual/83002178.py`; packet `models/oregon/by-gers/652da229-990b-4a07-b9c5-1d44c2e2340d/model.gltf` +
`metadata.json` (372632 bytes, sha256 193f9c0509a1e251…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/83002178.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
