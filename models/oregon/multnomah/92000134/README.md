---
nrhp_ref: '92000134'
nrhp_refs_all:
- '92000134'
name: Graham, Thomas, Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6031 SE. Stark St.
gers_id: c42d93d8-78ce-46a6-ab45-eae936d33509
status: finished
publishable: true
held_reason: null
lon: -122.6016843
lat: 45.5194312
eave_height_m: 7.5
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000134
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
source_script: pipeline/manual/92000134.py
model_file: models/oregon/multnomah/models-by-gers/c42d93d8-78ce-46a6-ab45-eae936d33509.gltf
index: models/oregon/multnomah/index.yaml
---

# 92000134 — Graham, Thomas, Building

6031 SE. Stark St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c42d93d8-78ce-46a6-ab45-eae936d33509`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000134.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000134 — Graham, Thomas, Building (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1910 2st wood-frame commercial bldg facing S, flat roof, bracketed cornice, storefront recessed under 2nd story on four fluted columns, large display windows/transoms, 1/1 sash above; photos viewed

Model: Overture footprint/GERS `c42d93d8-78ce-46a6-ab45-eae936d33509` roots shape/orientation/size; eave 7.5 m, total 8.5 m; model bbox approx 9.4 x 24.1 m plan, 7.9 m high. Packet `models/oregon/by-gers/c42d93d8-78ce-46a6-ab45-eae936d33509/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/92000134.py`, render1, render2, `models/oregon/by-gers/c42d93d8-78ce-46a6-ab45-eae936d33509/model.gltf`, `models/oregon/by-gers/c42d93d8-78ce-46a6-ab45-eae936d33509/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: four fluted columns supporting 2nd story over recessed storefront added, bracketed cornice crests. Regenerated bespoke script (no procedural generator), render3 saved: render3.
