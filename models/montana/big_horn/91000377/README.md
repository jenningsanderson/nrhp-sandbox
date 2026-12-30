---
nrhp_ref: '91000377'
nrhp_refs_all:
- '91000377'
name: Kopriva, Francis, House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 416 Crawford Ave.
gers_id: b51305c3-3919-4525-858a-b8dd101392db
status: finished
publishable: true
held_reason: null
lon: -107.61230626000001
lat: 45.73291012
eave_height_m: 4.15
total_height_m: 7.38
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000377
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict publishable in judge_summary; sculpting package verdict UNJUDGED (no JUDGE.md, no rubric scores). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 14.2x9.0m rectangle long E-W consistent with east-front house
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to
    conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script
    pipeline/manual/91000377.py rooted in Overture footprint/GERS, no generic generator, no photo textures.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000377.py
model_file: models/montana/big_horn/models-by-gers/b51305c3-3919-4525-858a-b8dd101392db.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.61230626000001
  lat: 45.73291012
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000e2a2a4d12ee75ac0896f7209d1dd464052c543ce31e75ac02a67391ad1dd464058e13bd631e75ac013bb1171cedd46401e5f31d92ee75ac073c34a60cedd4640e2a2a4d12ee75ac0896f7209d1dd4640
  bbox:
  - -107.6124168
  - 45.7328606
  - -107.6122326
  - 45.7329438
  index_anchor_offset_m: 19.21
---

# 91000377 — Kopriva, Francis, House

416 Crawford Ave., Hardin, Big Horn County, Montana.

Status **finished**. GERS `b51305c3-3919-4525-858a-b8dd101392db`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000377.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 14.2x9.0m rectangle long E-W consistent with east-front house

## Gaps

- Siding/shingle texture suggested by color bands only
- Porch extends east beyond footprint; rear balcony in photo not in text, not modeled

## Judge / review summary

Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/91000377.py rooted in Overture footprint/GERS, no generic generator, no photo textures. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000377 manual model review**

Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/91000377.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

Craftsman 1.5st lap/shingle bands N/S dormers east glassed porch south bay brick chimney. Render1 dormers/porch glass oversize; reduced dormers, mullioned porch render2.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): publishable. Ridge lowered 6.9->6.25, dormers shrunk/inset with smaller windows, chimney shortened/darkened, porch glass lowered with mullion rail + porch ridge lowered, upper windows smaller, side windows 3, knee brackets shrunk/inset, shingle band darkened. Remaining: texture by color only, porch beyond footprint, rear balcony not modeled. Iterations: 3.
