---
nrhp_ref: '03000072'
nrhp_refs_all:
- '03000072'
name: Peck Bros. and Bartle Tire Service Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 900 SW 13th Ave.
gers_id: 703c0c09-b6f9-43c2-9b54-30864d6b8f9a
status: finished
publishable: true
held_reason: null
lon: -122.6857066
lat: 45.5192891
eave_height_m: 8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000072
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
source_script: pipeline/manual/03000072.py
model_file: models/oregon/multnomah/models-by-gers/703c0c09-b6f9-43c2-9b54-30864d6b8f9a.gltf
index: models/oregon/multnomah/index.yaml
---

# 03000072 — Peck Bros. and Bartle Tire Service Company Building

900 SW 13th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `703c0c09-b6f9-43c2-9b54-30864d6b8f9a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000072.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03000072 — Peck Bros. and Bartle Tire Service Company Building (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1927 Mission Revival 2st stucco tire bldg, near-square with angled SW corner entry, flat roof tile coping, pilasters curvilinear capitals, blind-arch upper windows, large plate glass/transoms; photos viewed

Model: Overture footprint/GERS `703c0c09-b6f9-43c2-9b54-30864d6b8f9a` roots shape/orientation/size; eave 8 m, total 9.5 m; model bbox approx 27.6 x 26.4 m plan, 8.4 m high. Packet `models/oregon/by-gers/703c0c09-b6f9-43c2-9b54-30864d6b8f9a/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/03000072.py`, render1, render2, `models/oregon/by-gers/703c0c09-b6f9-43c2-9b54-30864d6b8f9a/model.gltf`, `models/oregon/by-gers/703c0c09-b6f9-43c2-9b54-30864d6b8f9a/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: angled-corner arched entry + tile coping band added per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
