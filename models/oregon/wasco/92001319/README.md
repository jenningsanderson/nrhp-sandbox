---
nrhp_ref: '92001319'
nrhp_refs_all:
- '92001319'
name: French, Edward, House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 515 Liberty St.
gers_id: b6c14548-4f8a-492c-9b61-992097ee5f5c
status: finished
publishable: true
held_reason: null
lon: -121.1874111
lat: 45.6011929
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001319
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001319.py
model_file: models/oregon/wasco/models-by-gers/b6c14548-4f8a-492c-9b61-992097ee5f5c.gltf
index: models/oregon/wasco/index.yaml
---

# 92001319 — French, Edward, House

515 Liberty St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `b6c14548-4f8a-492c-9b61-992097ee5f5c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001319.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001319 — French, Edward, House (The Dalles)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Italianate/Stick-Eastlake 1865/1900 Crandall, 2st wood weatherboard, east triple bay full porch wraps south 5 posts, south 2st bay, north 2st bay under gable, arched accents vertical, west upper porch enclosed, deck 1991. Photos historic east porch arcade, 1991 bays/chimneys

Model: bespoke `pipeline/manual/92001319.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 215 m2, GERS `b6c14548-4f8a-492c-9b61-992097ee5f5c`).
Eave 6.4 m, total 9.0 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip scaled 0.90.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/92001319.py`; packet `models/oregon/by-gers/b6c14548-4f8a-492c-9b61-992097ee5f5c/model.gltf` +
`metadata.json` (183355 bytes, sha256 ed4581c4c98a0ea0…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/92001319.py`: full-width five-post east porch wrapping south and two-story bays were a slab; added columned porch runs and bay. Regenerated; render3 viewed (render3). Verdict: Publishable.
