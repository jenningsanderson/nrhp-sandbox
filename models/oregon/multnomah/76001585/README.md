---
nrhp_ref: '76001585'
nrhp_refs_all:
- '76001585'
name: Paramount Theatre
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1037 SW Broadway
gers_id: e71890ee-32f2-4139-b030-154ff6103e91
status: finished
publishable: true
held_reason: null
lon: -122.6815601
lat: 45.5171493
eave_height_m: 18
total_height_m: 23
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001585
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/76001585.py
model_file: models/oregon/multnomah/models-by-gers/e71890ee-32f2-4139-b030-154ff6103e91.gltf
index: models/oregon/multnomah/index.yaml
---

# 76001585 — Paramount Theatre

1037 SW Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `e71890ee-32f2-4139-b030-154ff6103e91`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001585.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**76001585 — Paramount Theatre (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1927-28 Paramount Theatre L-plan, light brick cast-stone trim, E Broadway facade tall Paramount window over marquee, blind arcade arch motif S/W, tall auditorium/fly mass behind lobby; photo viewed

Model: Overture footprint/GERS `e71890ee-32f2-4139-b030-154ff6103e91` roots shape/orientation/size; eave 18 m, total 22 m; model bbox approx 61.6 x 78.5 m plan, 20.0 m high. Packet `models/oregon/by-gers/e71890ee-32f2-4139-b030-154ff6103e91/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/76001585.py`, render1, render2, `models/oregon/by-gers/e71890ee-32f2-4139-b030-154ff6103e91/model.gltf`, `models/oregon/by-gers/e71890ee-32f2-4139-b030-154ff6103e91/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: Paramount vertical sign raised (TOTAL 22->23), marquee deepened, blind-arcade arches added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
