---
nrhp_ref: '79003738'
nrhp_refs_all:
- '79003738'
name: Ambassador Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1209 SW 6th Ave.
gers_id: 74d9fc80-1d52-4b6a-a6ca-c9e23857c697
status: finished
publishable: true
held_reason: null
lon: -122.6809985
lat: 45.5156381
eave_height_m: 27.9
total_height_m: 29.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003738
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
source_script: pipeline/manual/79003738.py
model_file: models/oregon/multnomah/models-by-gers/74d9fc80-1d52-4b6a-a6ca-c9e23857c697.gltf
index: models/oregon/multnomah/index.yaml
---

# 79003738 — Ambassador Apartments

1209 SW 6th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `74d9fc80-1d52-4b6a-a6ca-c9e23857c697`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003738.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79003738 — Ambassador Apartments (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 9st H-plan Columbian brick/Boise sandstone Period/Jacobethan, east recess entry bay projections ground-to-roof crenelated parapet balustrade, north/south bays from 3rd belt course, quoining escutcheons broken-pediment 3rd unit; photos east recess entry + east facade

Model: bespoke `pipeline/manual/79003738.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 748 m2, GERS `74d9fc80-1d52-4b6a-a6ca-c9e23857c697`).
Eave 27.9 m, total 29.5 m, roof `flat`.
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


Files: script `pipeline/manual/79003738.py`; packet `models/oregon/by-gers/74d9fc80-1d52-4b6a-a6ca-c9e23857c697/model.gltf` +
`metadata.json` (922188 bytes, sha256 3553b4b2f8e3b46a…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/79003738.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
