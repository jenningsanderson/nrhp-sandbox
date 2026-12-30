---
nrhp_ref: '79002098'
nrhp_refs_all:
- '79002098'
name: St. Paul Roman Catholic Church
state: oregon
county: Marion
county_slug: marion
city: St. Paul
address: Off OR 219
gers_id: a6dd5b42-bcb4-4bb0-b255-320fe7b511c5
status: finished
publishable: true
held_reason: null
lon: -122.9783378
lat: 45.21172
eave_height_m: 8
total_height_m: 29.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002098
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
source_script: pipeline/manual/79002098.py
model_file: models/oregon/marion/models-by-gers/a6dd5b42-bcb4-4bb0-b255-320fe7b511c5.gltf
index: models/oregon/marion/index.yaml
---

# 79002098 — St. Paul Roman Catholic Church

Off OR 219, St. Paul, Marion County, Oregon.

Status **finished**. GERS `a6dd5b42-bcb4-4bb0-b255-320fe7b511c5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002098.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002098 — St. Paul Roman Catholic Church (St. Paul, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1846 brick Gothic Revival cruciform church nave 45x100ft transepts, steep gable, pointed-arch openings wood tracery, 1898 SE vestibule/belfry 92ft spire with cross, rose window, buttresses; photos viewed

Model: Overture footprint/GERS `a6dd5b42-bcb4-4bb0-b255-320fe7b511c5` roots shape/orientation/size; eave 8 m, total 28 m; model bbox approx 39.5 x 30.0 m plan, 29.2 m high. Packet `models/oregon/by-gers/a6dd5b42-bcb4-4bb0-b255-320fe7b511c5/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/79002098.py`, render1, render2, `models/oregon/by-gers/a6dd5b42-bcb4-4bb0-b255-320fe7b511c5/model.gltf`, `models/oregon/by-gers/a6dd5b42-bcb4-4bb0-b255-320fe7b511c5/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: rose window arch + entry buttresses added, TOTAL to cross top 29.2 (92ft spire). Regenerated bespoke script (no procedural generator), render3 saved: render3.
