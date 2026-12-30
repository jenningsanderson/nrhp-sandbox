---
nrhp_ref: '82003736'
nrhp_refs_all:
- '82003736'
name: Queen of Angels Priory
state: oregon
county: Marion
county_slug: marion
city: Mount Angel
address: 840 S. Main St.
gers_id: 19541ce6-e8e1-4d81-bc35-2325aa3ef37f
status: finished
publishable: true
held_reason: null
lon: -122.80061464657368
lat: 45.06261858481898
eave_height_m: 13.2
total_height_m: 21.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003736.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003736.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003736
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 2311m2/58x107m spans whole priory complex
    beyond 37x120ft main block + U wings; modelled on footprint, needs rematch | Verdict: HELD after independent
    review. independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent
    review'
sculpt: sculpt.py
source_script: pipeline/manual/82003736.py
model_file: models/oregon/marion/models-by-gers/19541ce6-e8e1-4d81-bc35-2325aa3ef37f.gltf
index: models/oregon/marion/index.yaml
---

# 82003736 — Queen of Angels Priory

840 S. Main St., Mount Angel, Marion County, Oregon.

Status **finished**. GERS `19541ce6-e8e1-4d81-bc35-2325aa3ef37f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003736.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Main/wings massing simplified; footprint-fit borderline 2.5

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 2311m2/58x107m spans whole priory complex beyond 37x120ft main block + U wings; modelled on footprint, needs rematch | Verdict: HELD after independent review. independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003736 — Queen of Angels Priory (Mount Angel)**

Verdict: HELD — Footprint 2311m2/58x107m spans whole priory complex beyond 37x120ft main block + U wings; modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 4st brick convent 37x120ft high stuccoed basement, Mansard attic dormers, west front symmetrical 5 bays each side central hip pavilion, segmental 2nd/round-arch 3rd sash, porch deck, square louvered belfry spire cross, 1902/1913 U wings; photos historic west front + north/west

Model: bespoke `pipeline/manual/82003736.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 2311 m2, GERS `19541ce6-e8e1-4d81-bc35-2325aa3ef37f`).
Eave 13.5 m, total 16.5 m, roof `flat`.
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
Footprint mismatch: footprint-merged-complex — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/82003736.py`; packet `models/oregon/by-gers/19541ce6-e8e1-4d81-bc35-2325aa3ef37f/model.gltf` +
`metadata.json` (1473262 bytes, sha256 2f1ac372e6906143…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 2311m2/58x107m spans whole priory complex beyond 37x120ft main block + U wings; modelled on footprint, needs rematch.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: Section 7/photo: Mansard attic with dormers and a louvered belfry spire, not a flat roof; roof rebuilt as footprint hip (Mansard read) and belfry spire shortened from 24.5 m. Still held (complex footprint).

Regenerated from bespoke `pipeline/manual/82003736.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
