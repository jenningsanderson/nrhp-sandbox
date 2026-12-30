---
nrhp_ref: '80003386'
nrhp_refs_all:
- '80003386'
name: Townley, W. J., House
state: oregon
county: Union
county_slug: union
city: Union
address: 782 N. 5th St.
gers_id: 2b124339-232e-4091-b59d-90250698a3ae
status: finished
publishable: true
held_reason: null
lon: -117.8716387
lat: 45.2141021
eave_height_m: 7.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003386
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
source_script: pipeline/manual/80003386.py
model_file: models/oregon/union/models-by-gers/2b124339-232e-4091-b59d-90250698a3ae.gltf
index: models/oregon/union/index.yaml
---

# 80003386 — Townley, W. J., House

782 N. 5th St., Union, Union County, Oregon.

Status **finished**. GERS `2b124339-232e-4091-b59d-90250698a3ae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003386.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003386 — Townley, W. J., House (Union)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Queen Anne frame stone foundation, east veranda wrap NE, high hip front lateral gable rear, 3 massive brick chimneys, gablets variegated siding bays balconies, pedimented front gablet; photo east front

Model: bespoke `pipeline/manual/80003386.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 183 m2, GERS `2b124339-232e-4091-b59d-90250698a3ae`).
Eave 7.2 m, total 11.6 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: high hip too shallow, dormer buried; ridge raised, dormer enlarged. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003386.py`; packet `models/oregon/by-gers/2b124339-232e-4091-b59d-90250698a3ae/model.gltf` +
`metadata.json` (92452 bytes, sha256 2c9e3da6c2f5…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: pedimented front gablet, wrap veranda and three massive side chimneys missing; gablet, columned veranda and enlarged chimneys added.

Regenerated from bespoke `pipeline/manual/80003386.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
