---
nrhp_ref: '05001456'
nrhp_refs_all:
- '05001456'
name: Carpenter, A.S.V., and Helen Bundy House
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 1677 Old Stage Rd.
gers_id: 059a5718-cb7d-4c4e-9a6e-129b9b7b406a
status: finished
publishable: true
held_reason: null
lon: -122.9610399
lat: 42.3413868
eave_height_m: 7
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001456
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05001456.py
model_file: models/oregon/jackson/models-by-gers/059a5718-cb7d-4c4e-9a6e-129b9b7b406a.gltf
index: models/oregon/jackson/index.yaml
---

# 05001456 — Carpenter, A.S.V., and Helen Bundy House

1677 Old Stage Rd., Central Point, Jackson County, Oregon.

Status **finished**. GERS `059a5718-cb7d-4c4e-9a6e-129b9b7b406a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001456.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001456 — Carpenter, A.S.V., and Helen Bundy House (Central Point, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 'Topsides' English Cottage/Tudor main house 2.5st masonry, stone-tile walls, steep intersecting roofs, two front gables, gable dormers with brown cut shingles, steel sash; estate outbuildings excluded; photos viewed

Model: Overture footprint/GERS `059a5718-cb7d-4c4e-9a6e-129b9b7b406a` roots shape/orientation/size; eave 7 m, total 11.5 m; model bbox approx 22.7 x 29.1 m plan, 11.5 m high. Packet `models/oregon/by-gers/059a5718-cb7d-4c4e-9a6e-129b9b7b406a/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/05001456.py`, render1, render2, `models/oregon/by-gers/059a5718-cb7d-4c4e-9a6e-129b9b7b406a/model.gltf`, `models/oregon/by-gers/059a5718-cb7d-4c4e-9a6e-129b9b7b406a/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: gable dormers (4) and two masonry chimneys added per Sec7/photo (were absent). Regenerated bespoke script (no procedural generator), render3 saved: render3.
