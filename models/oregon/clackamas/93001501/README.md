---
nrhp_ref: '93001501'
nrhp_refs_all:
- '93001501'
name: Lewthwaite--Moffatt House
state: oregon
county: Clackamas
county_slug: clackamas
city: West Linn
address: 4891 Willamette Falls Dr.
gers_id: f8f52dc6-6377-4114-b41e-ccebcd683021
status: finished
publishable: true
held_reason: null
lon: -122.6121559
lat: 45.3600552
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001501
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
source_script: pipeline/manual/93001501.py
model_file: models/oregon/clackamas/models-by-gers/f8f52dc6-6377-4114-b41e-ccebcd683021.gltf
index: models/oregon/clackamas/index.yaml
---

# 93001501 — Lewthwaite--Moffatt House

4891 Willamette Falls Dr., West Linn, Clackamas County, Oregon.

Status **finished**. GERS `f8f52dc6-6377-4114-b41e-ccebcd683021`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001501.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001501 — Lewthwaite--Moffatt House (West Linn)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Queen Anne weatherboard, complex gable roof hips at south, corner tower conical roof, hip porch across primary facade wrap SE, 2nd-story porch pedimented gable, corbelled stucco chimney; photo east elevation

Model: bespoke `pipeline/manual/93001501.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 195 m2, GERS `f8f52dc6-6377-4114-b41e-ccebcd683021`).
Eave 7.0 m, total 10.6 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: corner tower sat detached at rear; moved to front corner. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/93001501.py`; packet `models/oregon/by-gers/f8f52dc6-6377-4114-b41e-ccebcd683021/model.gltf` +
`metadata.json` (100983 bytes, sha256 9448219373da…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: corner tower with conical roof was hidden/undersized and two-storey porch was a slab; front-corner turret, two-level porch and pedimented upper gable added.

Regenerated from bespoke `pipeline/manual/93001501.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
