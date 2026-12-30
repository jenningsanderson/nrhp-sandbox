---
nrhp_ref: '89001867'
nrhp_refs_all:
- '89001867'
name: Shindler, William, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Milwaukie
address: 3235 SE. Harrison St.
gers_id: 6832b773-71d6-4c70-a518-ffddada4cc6b
status: finished
publishable: true
held_reason: null
lon: -122.62888230000001
lat: 45.4468927
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001867.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001867.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001867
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
source_script: pipeline/manual/89001867.py
model_file: models/oregon/clackamas/models-by-gers/6832b773-71d6-4c70-a518-ffddada4cc6b.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.62888230000001
  lat: 45.4468927
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000bb89100d41a85ec0325b0de434b94640af68290f41a85ec0d4ba682332b946409f967a713da85ec0c37d891d32b94640e157f66e3da85ec08c5e57dd34b94640bb89100d41a85ec0325b0de434b94640
  bbox:
  - -122.6289709
  - 45.4468419
  - -122.6287496
  - 45.4469266
  index_anchor_offset_m: 1.96
---

# 89001867 — Shindler, William, House

3235 SE. Harrison St., Milwaukie, Clackamas County, Oregon.

Status **finished**. GERS `6832b773-71d6-4c70-a518-ffddada4cc6b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001867.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001867 — Shindler, William, House (Milwaukie)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Vernacular Italianate L-plan 25x48ft, steep gable main volume N-S + lower east wing, weatherboard elongated sash architrave, polygonal bay flat roof eave brackets; photo south elevation

Model: bespoke `pipeline/manual/89001867.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 161 m2, GERS `6832b773-71d6-4c70-a518-ffddada4cc6b`).
Eave 6.6 m, total 10.4 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: steep main gable shallow; ridge raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89001867.py`; packet `models/oregon/by-gers/6832b773-71d6-4c70-a518-ffddada4cc6b/model.gltf` +
`metadata.json` (94621 bytes, sha256 87f53ad73510…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: polygonal Italianate bay and wraparound battered-column porch missing; bay, columned porch and lower east-wing roof band added.

Regenerated from bespoke `pipeline/manual/89001867.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
