---
nrhp_ref: '78002288'
nrhp_refs_all:
- '78002288'
name: IOOF Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 49--57 N. Main St.
gers_id: 3599f036-7d49-47fc-9366-5c75b0c85c54
status: finished
publishable: true
held_reason: null
lon: -122.7158599
lat: 42.1976985
eave_height_m: 9
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002288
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
source_script: pipeline/manual/78002288.py
model_file: models/oregon/jackson/models-by-gers/3599f036-7d49-47fc-9366-5c75b0c85c54.gltf
index: models/oregon/jackson/index.yaml
---

# 78002288 — IOOF Building

49--57 N. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `3599f036-7d49-47fc-9366-5c75b0c85c54`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002288.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002288 — IOOF Building (Ashland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 2st eclectic brick IOOF commercial bldg, S front, upper 4/4 sash, cornice/brick coping/parapet metal finials, awning over remodeled storefronts, rear additions in footprint; photos viewed

Model: Overture footprint/GERS `3599f036-7d49-47fc-9366-5c75b0c85c54` roots shape/orientation/size; eave 9 m, total 10.5 m; model bbox approx 23.5 x 22.1 m plan, 9.7 m high. Packet `models/oregon/by-gers/3599f036-7d49-47fc-9366-5c75b0c85c54/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/78002288.py`, render1, render2, `models/oregon/by-gers/3599f036-7d49-47fc-9366-5c75b0c85c54/model.gltf`, `models/oregon/by-gers/3599f036-7d49-47fc-9366-5c75b0c85c54/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: parapet finials increased, cornice band strengthened per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
