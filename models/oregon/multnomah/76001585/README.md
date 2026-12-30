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
lon: -122.68140060000002
lat: 45.517118833333335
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
anchor:
  lon: -122.68140060000002
  lat: 45.517118833333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000120000001101e20998ab5ec06ee6464728c2464095f9a29897ab5ec062d630e829c24640f88491039bab5ec0a2ed98ba2bc2464081994a9a9aab5ec03cac263e2dc24640f2f2cf679bab5ec0d1f533ab2dc24640f95cb75299ab5ec0c19f2b5b35c2464094b1eb2898ab5ec0a1bc8fa339c24640e1b88c9b9aab5ec006966df13ac24640fd9a51989cab5ec0cf4e61003cc246405c3e92929eab5ec004487e0e3dc24640c63368e89fab5ec02ead86c43dc24640371ac05ba0ab5ec06a41391b3cc24640e8e3350aa4ab5ec00cc62d8b2ec246401d0e0176a4ab5ec0a28b3cff2cc24640f1d2f2a89dab5ec0091b9e5e29c24640c91a9a579aab5ec015fda19927c246404d47a57d98ab5ec016bb229d26c246401101e20998ab5ec06ee6464728c24640
  bbox:
  - -122.6819129
  - 45.5168034
  - -122.6811277
  - 45.51751
  index_anchor_offset_m: 12.89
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
