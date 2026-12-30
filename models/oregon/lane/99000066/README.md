---
nrhp_ref: '99000066'
nrhp_refs_all:
- '99000066'
name: Morse, Wayne, Farm
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 595 Crest Dr.
gers_id: 21767d3a-73d6-46cb-a7a4-e3caacc46d9c
status: finished
publishable: true
held_reason: null
lon: -123.10108863999999
lat: 44.021720720000005
eave_height_m: 6.5
total_height_m: 10
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000066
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
source_script: pipeline/manual/99000066.py
model_file: models/oregon/lane/models-by-gers/21767d3a-73d6-46cb-a7a4-e3caacc46d9c.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.10108863999999
  lat: 44.021720720000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ab4e18de76c65ec0e7204322c802464010c935aa78c65ec00a1f0027ca024640a499dd497ac65ec03bdd1e29c70246400a7f2b7e78c65ec018df6124c5024640ab4e18de76c65ec0e7204322c8024640
  bbox:
  - -123.1012139
  - 44.0216413
  - -123.1010051
  - 44.0217942
  index_anchor_offset_m: 1.7
---

# 99000066 — Morse, Wayne, Farm

595 Crest Dr., Eugene, Lane County, Oregon.

Status **finished**. GERS `21767d3a-73d6-46cb-a7a4-e3caacc46d9c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000066 — Morse, Wayne, Farm (Eugene, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1936 2st Colonial Revival wood-shingle house facing SW, simple gable roof green asphalt shingles, asymmetrical tiered plan, attached converted garage SE, central multi-flue chimney; auxiliary garage/stable excluded; photos viewed

Model: Overture footprint/GERS `21767d3a-73d6-46cb-a7a4-e3caacc46d9c` roots shape/orientation/size; eave 6.5 m, total 10 m; model bbox approx 17.3 x 17.5 m plan, 10.0 m high. Packet `models/oregon/by-gers/21767d3a-73d6-46cb-a7a4-e3caacc46d9c/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/99000066.py`, render1, render2, `models/oregon/by-gers/21767d3a-73d6-46cb-a7a4-e3caacc46d9c/model.gltf`, `models/oregon/by-gers/21767d3a-73d6-46cb-a7a4-e3caacc46d9c/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: walls corrected white->wood-shingle tone, central multi-flue chimney enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3.
