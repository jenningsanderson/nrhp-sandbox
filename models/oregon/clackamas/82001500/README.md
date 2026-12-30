---
nrhp_ref: '82001500'
nrhp_refs_all:
- '82001500'
name: Kraft-Brandes-Culberston Farmstead
state: oregon
county: Clackamas
county_slug: clackamas
city: Canby
address: N of Canby at 2525 N. Baker Dr.
gers_id: 15513ec2-851b-402e-9492-1db3c6bf9385
status: finished
publishable: true
held_reason: null
lon: -122.7058256
lat: 45.2867346
eave_height_m: 6
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001500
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
source_script: pipeline/manual/82001500.py
model_file: models/oregon/clackamas/models-by-gers/15513ec2-851b-402e-9492-1db3c6bf9385.gltf
index: models/oregon/clackamas/index.yaml
---

# 82001500 — Kraft-Brandes-Culberston Farmstead

N of Canby at 2525 N. Baker Dr., Canby, Clackamas County, Oregon.

Status **finished**. GERS `15513ec2-851b-402e-9492-1db3c6bf9385`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001500.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82001500 — Kraft-Brandes-Culberston Farmstead (Canby, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1910/1922 Bungalow farmhouse 32x50ft 2.5st, weatherboard, steep 45deg gable, shingle gable ends/dormers, wraparound double veranda N/W/S explaining footprint, two brick flues; barn/pumphouse excluded; photos viewed

Model: Overture footprint/GERS `15513ec2-851b-402e-9492-1db3c6bf9385` roots shape/orientation/size; eave 6 m, total 10.5 m; model bbox approx 15.2 x 19.8 m plan, 10.5 m high. Packet `models/oregon/by-gers/15513ec2-851b-402e-9492-1db3c6bf9385/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/82001500.py`, render1, render2, `models/oregon/by-gers/15513ec2-851b-402e-9492-1db3c6bf9385/model.gltf`, `models/oregon/by-gers/15513ec2-851b-402e-9492-1db3c6bf9385/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: spurious balcony strips replaced with three shingle dormers, veranda deepened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
