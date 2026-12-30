---
nrhp_ref: '89000099'
nrhp_refs_all:
- '89000099'
name: Bagdad Theatre
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3708--26 SE Hawthorne
gers_id: 39eb5c0e-f508-4b73-bf19-78e9cc02ee4e
status: finished
publishable: true
held_reason: null
lon: -122.6254246
lat: 45.5117851
eave_height_m: 13
total_height_m: 20
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000099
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
source_script: pipeline/manual/89000099.py
model_file: models/oregon/multnomah/models-by-gers/39eb5c0e-f508-4b73-bf19-78e9cc02ee4e.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000099 — Bagdad Theatre

3708--26 SE Hawthorne, Portland, Multnomah County, Oregon.

Status **finished**. GERS `39eb5c0e-f508-4b73-bf19-78e9cc02ee4e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000099.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000099 — Bagdad Theatre (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: Bagdad Theatre Mission/Spanish Colonial stucco, lot-filling varied heights N 3.5st/mid 3/S 5, truncated hip red tile roof N half, flat theatre/S roofs, N storefronts tile hoods, casements blind arches balconets, vertical sign; photos viewed

Model: Overture footprint/GERS `39eb5c0e-f508-4b73-bf19-78e9cc02ee4e` roots shape/orientation/size; eave 13 m, total 16.5 m; model bbox approx 36.9 x 45.3 m plan, 18.0 m high. Packet `models/oregon/by-gers/39eb5c0e-f508-4b73-bf19-78e9cc02ee4e/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/89000099.py`, render1, render2, `models/oregon/by-gers/39eb5c0e-f508-4b73-bf19-78e9cc02ee4e/model.gltf`, `models/oregon/by-gers/39eb5c0e-f508-4b73-bf19-78e9cc02ee4e/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: vertical sign raised/enlarged (TOTAL 16.5->20), marquee awning deepened per historic photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
