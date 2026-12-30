---
nrhp_ref: '11000977'
nrhp_refs_all:
- '11000977'
name: Winn Barn
state: oregon
county: Umatilla
county_slug: umatilla
city: Weston
address: 79560 Winn Rd.
gers_id: a49eacfc-38c3-4c8d-bb91-740402535eec
status: finished
publishable: true
held_reason: null
lon: -118.4060625
lat: 45.8409089
eave_height_m: 4.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000977.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000977.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000977
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/11000977.py
model_file: models/oregon/umatilla/models-by-gers/a49eacfc-38c3-4c8d-bb91-740402535eec.gltf
index: models/oregon/umatilla/index.yaml
---

# 11000977 — Winn Barn

79560 Winn Rd., Weston, Umatilla County, Oregon.

Status **finished**. GERS `a49eacfc-38c3-4c8d-bb91-740402535eec`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000977.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000977 — Winn Barn (Weston)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text with embedded photos (Photos PDF not digitized). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 1916 2st gothic-arch barn 40x60ft barn-red shiplap white trim, wood-shingle curved roof flared eaves, 2 metal ventilators weathervanes ridge, east shed dormer, south diamond window Dutch doors; embedded photos in Text (Photos PDF not digitized) color ext viewed

Model: bespoke `pipeline/manual/11000977.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 213 m2, GERS `a49eacfc-38c3-4c8d-bb91-740402535eec`).
Eave 4.0 m, total 10.8 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.


Files: script `pipeline/manual/11000977.py`; packet `models/oregon/by-gers/a49eacfc-38c3-4c8d-bb91-740402535eec/model.gltf` +
`metadata.json` (114183 bytes, sha256 ddd2ed7a8eb16780…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: embedded photos: long barn sides have only low windows under the gothic-arch roof (upper windows are in the gable ends/dormer); removed the floating upper panel rows from both long sides. Ridge ventilators seated down onto the roof (were floating).

Regenerated from bespoke `pipeline/manual/11000977.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
