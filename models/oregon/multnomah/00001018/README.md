---
nrhp_ref: 00001018
nrhp_refs_all:
- 00001018
name: Weinhard Brewery Complex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1131-1133 W. Burnside
gers_id: 2473a59f-c9a2-4009-9285-ec56f80b9218
status: finished
publishable: true
held_reason: null
lon: -122.6825058
lat: 45.5233329
eave_height_m: 18
total_height_m: 24
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001018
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
source_script: pipeline/manual/00001018.py
model_file: models/oregon/multnomah/models-by-gers/2473a59f-c9a2-4009-9285-ec56f80b9218.gltf
index: models/oregon/multnomah/index.yaml
---

# 00001018 — Weinhard Brewery Complex

1131-1133 W. Burnside, Portland, Multnomah County, Oregon.

Status **finished**. GERS `2473a59f-c9a2-4009-9285-ec56f80b9218`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001018.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00001018 — Weinhard Brewery Complex (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: Weinhard Brewery Complex 1906-07 red-brick Romanesque industrial complex in one footprint, varied multi-story masses, corbelled cornices, arched/12-1 sash openings, brew-house tower and tall chimney stacks; photos viewed

Model: Overture footprint/GERS `2473a59f-c9a2-4009-9285-ec56f80b9218` roots shape/orientation/size; eave 18 m, total 24 m; model bbox approx 45.5 x 60.6 m plan, 30.0 m high. Packet `models/oregon/by-gers/2473a59f-c9a2-4009-9285-ec56f80b9218/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/00001018.py`, render1, render2, `models/oregon/by-gers/2473a59f-c9a2-4009-9285-ec56f80b9218/model.gltf`, `models/oregon/by-gers/2473a59f-c9a2-4009-9285-ec56f80b9218/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: stepped brew-house mass + corbelled cornice band + chimney stacks strengthened (varied masses, not uniform block). Regenerated bespoke script (no procedural generator), render3 saved: render3.
