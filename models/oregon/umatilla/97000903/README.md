---
nrhp_ref: '97000903'
nrhp_refs_all:
- '97000903'
name: Koontz, James H. and Cynthia, House
state: oregon
county: Umatilla
county_slug: umatilla
city: Echo
address: 210 N. Dupont St.
gers_id: 8369d326-f48f-49fd-a6ae-868b68ad4791
status: finished
publishable: true
held_reason: null
lon: -119.1967245
lat: 45.74469526
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000903
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000903.py
model_file: models/oregon/umatilla/models-by-gers/8369d326-f48f-49fd-a6ae-868b68ad4791.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -119.1967245
  lat: 45.74469526
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000366d6bb095cc5dc0cf5a1b7453df46405e98f15b99cc5dc0f9abb65153df4640b27f434d99cc5dc060f3604150df46408a54bda195cc5dc036a2c56350df4640366d6bb095cc5dc0cf5a1b7453df4640
  bbox:
  - -119.1968603
  - 45.7446367
  - -119.1966328
  - 45.7447343
  index_anchor_offset_m: 2.03
---

# 97000903 — Koontz, James H. and Cynthia, House

210 N. Dupont St., Echo, Umatilla County, Oregon.

Status **finished**. GERS `8369d326-f48f-49fd-a6ae-868b68ad4791`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000903.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000903 — Koontz, James H. and Cynthia, House (Echo)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Italianate weatherboard square plan, truncated hip roof corbelled brick chimney, bracketed cornice, tall narrow windows projecting cornices, east front porch+balcony decorative balustrade; photo historic front

Model: bespoke `pipeline/manual/97000903.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 182 m2, GERS `8369d326-f48f-49fd-a6ae-868b68ad4791`).
Eave 6.8 m, total 9.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: truncated hip shallow, porch narrow; ridge raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/97000903.py`; packet `models/oregon/by-gers/8369d326-f48f-49fd-a6ae-868b68ad4791/model.gltf` +
`metadata.json` (94650 bytes, sha256 fdccefc2623a…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: east porch and balcony with decorative balustrade and bracketed cornice missing; two-level columned porch/balcony, cornice band and enlarged corbelled chimney added.

Regenerated from bespoke `pipeline/manual/97000903.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
