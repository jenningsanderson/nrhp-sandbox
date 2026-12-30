---
nrhp_ref: '88000098'
nrhp_refs_all:
- '88000098'
name: Campbell Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 530 NW Twenty-third Ave.
gers_id: 0a7700d6-2337-461f-820b-e59a5dd5935a
status: finished
publishable: true
held_reason: null
lon: -122.6982094
lat: 45.526731
eave_height_m: 14
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000098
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
source_script: pipeline/manual/88000098.py
model_file: models/oregon/multnomah/models-by-gers/0a7700d6-2337-461f-820b-e59a5dd5935a.gltf
index: models/oregon/multnomah/index.yaml
---

# 88000098 — Campbell Hotel

530 NW Twenty-third Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0a7700d6-2337-461f-820b-e59a5dd5935a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000098.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000098 — Campbell Hotel (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1912 Campbell Hotel 4st+raised basement U-plan Georgian Revival, pressed brick, W wings framing recessed entry court, 2st polygonal bays, arched 4th-floor windows, bracketed sheet-metal cornice, colossal Tuscan court porch; photos viewed

Model: Overture footprint/GERS `0a7700d6-2337-461f-820b-e59a5dd5935a` roots shape/orientation/size; eave 14 m, total 15.5 m; model bbox approx 25.5 x 32.5 m plan, 14.4 m high. Packet `models/oregon/by-gers/0a7700d6-2337-461f-820b-e59a5dd5935a/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/88000098.py`, render1, render2, `models/oregon/by-gers/0a7700d6-2337-461f-820b-e59a5dd5935a/model.gltf`, `models/oregon/by-gers/0a7700d6-2337-461f-820b-e59a5dd5935a/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: polygonal bays enlarged, colossal court columns raised, bracketed cornice crests added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
