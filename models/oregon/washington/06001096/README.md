---
nrhp_ref: 06001096
nrhp_refs_all:
- 06001096
name: Rice, Richard and Helen, House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 26385 N. W. Groveland Dr.
gers_id: ab3b5e1a-d45f-43fd-b0a2-aae4a15db32d
status: finished
publishable: true
held_reason: null
lon: -122.948364
lat: 45.5742695
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001096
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
source_script: pipeline/manual/06001096.py
model_file: models/oregon/washington/models-by-gers/ab3b5e1a-d45f-43fd-b0a2-aae4a15db32d.gltf
index: models/oregon/washington/index.yaml
---

# 06001096 — Rice, Richard and Helen, House

26385 N. W. Groveland Dr., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `ab3b5e1a-d45f-43fd-b0a2-aae4a15db32d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001096.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06001096 — Rice, Richard and Helen, House (Hillsboro, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1951-53 rambling 1st Ranch, Arizona sandstone ashlar, low-pitch red clay tile multi-hip roof wide boxed eaves, ribbon/plate glass, dramatic sandstone chimney through front slope, breezeway/garage in long footprint; photos viewed

Model: Overture footprint/GERS `ab3b5e1a-d45f-43fd-b0a2-aae4a15db32d` roots shape/orientation/size; eave 3.6 m, total 5.8 m; model bbox approx 49.0 x 19.1 m plan, 7.2 m high. Packet `models/oregon/by-gers/ab3b5e1a-d45f-43fd-b0a2-aae4a15db32d/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/06001096.py`, render1, render2, `models/oregon/by-gers/ab3b5e1a-d45f-43fd-b0a2-aae4a15db32d/model.gltf`, `models/oregon/by-gers/ab3b5e1a-d45f-43fd-b0a2-aae4a15db32d/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: dramatic sandstone chimney through front slope enlarged/raised, ribbon glass widened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
